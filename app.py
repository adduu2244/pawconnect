import os
import json
import uuid
from datetime import datetime
from functools import wraps
from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, session, jsonify, abort
)
from werkzeug.utils import secure_filename

from config import Config
from models import (
    db, User, Shelter, Pet, AdoptionRequest,
    RescueReport, RescueUpdateLog, LostFoundPet, Donation
)
from services.location_service import find_nearest_shelter, calculate_distance_km
from services.pawbuddy_ai import pawbuddy

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Ensure upload directory exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    db.init_app(app)
    return app

app = create_app()

# Helper for file upload validation
def allowed_file(filename):
    return '.' in filename and            filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def handle_file_upload(file_obj, default_url="https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=600&q=80"):
    if file_obj and file_obj.filename != '' and allowed_file(file_obj.filename):
        ext = file_obj.filename.rsplit('.', 1)[1].lower()
        unique_name = f"{uuid.uuid4().hex}.{ext}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_name)
        file_obj.save(filepath)
        return f"/static/uploads/{unique_name}"
    return default_url

# Authentication Decorators
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash("Please sign in to access this feature.", "warning")
            return redirect(url_for('login', next=request.url))
        return f(*args, **kwargs)
    return decorated_function

def shelter_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash("Please sign in first.", "warning")
            return redirect(url_for('login'))
        if session.get('user_role') not in ['shelter', 'admin']:
            flash("Access restricted to verified Shelters and NGOs.", "danger")
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function


# ==============================================================================
# 1. CORE & HOME ROUTES
# ==============================================================================
@app.route('/')
def index():
    featured_pets = Pet.query.filter_by(status='available').order_by(Pet.created_at.desc()).limit(4).all()
    
    stats = {
        'pets_available': Pet.query.filter_by(status='available').count(),
        'adoptions_count': AdoptionRequest.query.filter(AdoptionRequest.status.in_(['approved', 'completed'])).count(),
        'rescues_handled': RescueReport.query.count(),
        'shelters_count': Shelter.query.count()
    }
    return render_template('index.html', featured_pets=featured_pets, stats=stats)


@app.route('/about')
def about_page():
    return render_template('about.html')


# ==============================================================================
# 2. USER AUTHENTICATION & PROFILE
# ==============================================================================
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['user_name'] = user.name
            session['user_email'] = user.email
            session['user_role'] = user.role
            flash(f"Welcome back, {user.name}!", "success")
            
            next_page = request.args.get('next')
            if next_page:
                return redirect(next_page)
            if user.role in ['shelter', 'admin']:
                return redirect(url_for('shelter_dashboard'))
            return redirect(url_for('user_profile'))
        else:
            flash("Invalid email or password. Please try again.", "danger")

    return render_template('user/login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        phone = request.form.get('phone', '').strip()
        address = request.form.get('address', '').strip()
        city = request.form.get('city', 'Mumbai').strip()
        role = request.form.get('role', 'user')

        if not name or not email or not password:
            flash("Name, email, and password are required.", "danger")
            return redirect(url_for('register'))

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash("An account with this email already exists. Please sign in.", "warning")
            return redirect(url_for('login'))

        user = User(
            name=name,
            email=email,
            phone=phone,
            address=address,
            city=city,
            role=role
        )
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        # If registered as a shelter, create default shelter profile
        if role == 'shelter':
            shelter = Shelter(
                user_id=user.id,
                name=f"{name} Animal Care",
                contact_person=name,
                email=email,
                phone=phone or "+91 98200 00000",
                address=address or "Mumbai, Maharashtra",
                city=city,
                latitude=19.0760,
                longitude=72.8777,
                verified=True
            )
            db.session.add(shelter)
            db.session.commit()

        session['user_id'] = user.id
        session['user_name'] = user.name
        session['user_email'] = user.email
        session['user_role'] = user.role

        flash("Registration successful! Welcome to PawConnect.", "success")
        return redirect(url_for('user_profile'))

    return render_template('user/register.html')


@app.route('/logout')
def logout():
    session.clear()
    flash("You have been signed out successfully.", "info")
    return redirect(url_for('index'))


@app.route('/profile')
@login_required
def user_profile():
    user = User.query.get_or_404(session['user_id'])
    adoptions = AdoptionRequest.query.filter_by(user_id=user.id).order_by(AdoptionRequest.created_at.desc()).all()
    rescues = RescueReport.query.filter_by(user_id=user.id).order_by(RescueReport.created_at.desc()).all()
    return render_template('user/profile.html', user=user, adoptions=adoptions, rescues=rescues)


# ==============================================================================
# 3. PET ADOPTION MODULE
# ==============================================================================
@app.route('/pets')
@app.route('/pets/browse')
def browse_pets():
    query = Pet.query.filter_by(status='available')

    # Keyword search
    search_q = request.args.get('q', '').strip()
    if search_q:
        query = query.filter(
            (Pet.name.ilike(f"%{search_q}%")) |
            (Pet.breed.ilike(f"%{search_q}%")) |
            (Pet.description.ilike(f"%{search_q}%")) |
            (Pet.color.ilike(f"%{search_q}%"))
        )

    # Filter species
    species = request.args.get('species', '').strip()
    if species:
        query = query.filter_by(species=species)

    # Filter gender
    gender = request.args.get('gender', '').strip()
    if gender:
        query = query.filter_by(gender=gender)

    # Filter size
    size = request.args.get('size', '').strip()
    if size:
        query = query.filter_by(size=size)

    # Filter vaccination status
    vaccination = request.args.get('vaccination', '').strip()
    if vaccination:
        query = query.filter_by(vaccination_status=vaccination)

    pets = query.order_by(Pet.created_at.desc()).all()
    return render_template('pets/browse.html', pets=pets)


@app.route('/pets/<int:pet_id>')
def pet_detail(pet_id):
    pet = Pet.query.get_or_404(pet_id)
    return render_template('pets/detail.html', pet=pet)


@app.route('/pets/add', methods=['GET', 'POST'])
@shelter_required
def add_pet():
    shelter = Shelter.query.filter_by(user_id=session['user_id']).first()
    if not shelter:
        shelter = Shelter.query.first()  # Fallback to first shelter

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        species = request.form.get('species', 'Dog')
        breed = request.form.get('breed', 'Indie')
        age_years = int(request.form.get('age_years', 1))
        age_months = int(request.form.get('age_months', 0))
        gender = request.form.get('gender', 'Male')
        size = request.form.get('size', 'Medium')
        color = request.form.get('color', '')
        energy_level = request.form.get('energy_level', 'Moderate')
        vaccination_status = request.form.get('vaccination_status', 'Fully Vaccinated')
        description = request.form.get('description', '')
        medical_history = request.form.get('medical_history', '')
        special_needs = request.form.get('special_needs', 'None')

        # Handle image upload or URL
        image_file = request.files.get('pet_image_file')
        image_url = request.form.get('image_url', '').strip()
        
        if image_file and image_file.filename != '':
            final_img = handle_file_upload(image_file)
        elif image_url:
            final_img = image_url
        else:
            final_img = "https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=600&q=80"

        pet = Pet(
            shelter_id=shelter.id if shelter else 1,
            name=name,
            species=species,
            breed=breed,
            age_years=age_years,
            age_months=age_months,
            gender=gender,
            size=size,
            color=color,
            energy_level=energy_level,
            vaccination_status=vaccination_status,
            description=description,
            medical_history=medical_history,
            special_needs=special_needs,
            image_url=final_img,
            status='available'
        )
        db.session.add(pet)
        db.session.commit()

        flash(f"Pet '{name}' listed for adoption successfully!", "success")
        return redirect(url_for('pet_detail', pet_id=pet.id))

    return render_template('pets/add_pet.html')


@app.route('/adoption/apply/<int:pet_id>', methods=['GET', 'POST'])
def apply_adoption(pet_id):
    pet = Pet.query.get_or_404(pet_id)
    
    if request.method == 'POST':
        user_id = session.get('user_id')
        full_name = request.form.get('full_name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()
        address = request.form.get('address', '').strip()
        city = request.form.get('city', 'Mumbai').strip()
        housing_type = request.form.get('housing_type', 'Apartment')
        has_yard = bool(int(request.form.get('has_yard', 0)))
        other_pets = request.form.get('other_pets', 'None')
        pet_experience_years = int(request.form.get('pet_experience_years', 0))
        daily_hours_alone = int(request.form.get('daily_hours_alone', 4))
        reason = request.form.get('reason', '').strip()

        # If user is not logged in, find or create user record
        if not user_id:
            user = User.query.filter_by(email=email).first()
            if not user:
                user = User(
                    name=full_name,
                    email=email,
                    phone=phone,
                    address=address,
                    city=city,
                    role='user'
                )
                user.set_password('PawConnect2026')
                db.session.add(user)
                db.session.commit()
            user_id = user.id
            session['user_id'] = user.id
            session['user_name'] = user.name
            session['user_email'] = user.email
            session['user_role'] = user.role

        req = AdoptionRequest(
            user_id=user_id,
            pet_id=pet.id,
            full_name=full_name,
            email=email,
            phone=phone,
            address=address,
            city=city,
            housing_type=housing_type,
            has_yard=has_yard,
            other_pets=other_pets,
            pet_experience_years=pet_experience_years,
            daily_hours_alone=daily_hours_alone,
            reason=reason,
            status='pending'
        )
        db.session.add(req)
        db.session.commit()

        flash(f"Adoption application submitted for {pet.name}! You can track live progress below.", "success")
        return redirect(url_for('track_adoption', request_id=req.id))

    return render_template('adoption/apply.html', pet=pet)


@app.route('/adoption/track/<int:request_id>')
def track_adoption(request_id):
    req = AdoptionRequest.query.get_or_404(request_id)
    return render_template('adoption/track.html', req=req)


# ==============================================================================
# 4. EMERGENCY RESCUE MODULE
# ==============================================================================
@app.route('/rescue/report', methods=['GET', 'POST'])
def report_rescue():
    if request.method == 'POST':
        reporter_name = request.form.get('reporter_name', '').strip()
        reporter_phone = request.form.get('reporter_phone', '').strip()
        reporter_email = request.form.get('reporter_email', '').strip()
        report_type = request.form.get('report_type', 'Injured Animal')
        urgency = request.form.get('urgency', 'high')
        animal_type = request.form.get('animal_type', 'Dog')
        description = request.form.get('description', '').strip()
        location_address = request.form.get('location_address', '').strip()
        landmark = request.form.get('landmark', '').strip()
        
        try:
            latitude = float(request.form.get('latitude', 19.0760))
            longitude = float(request.form.get('longitude', 72.8777))
        except (ValueError, TypeError):
            latitude, longitude = 19.0760, 72.8777

        # Image file upload
        image_file = request.files.get('rescue_image_file')
        image_url = request.form.get('image_url', '').strip()
        if image_file and image_file.filename != '':
            final_img = handle_file_upload(image_file, default_url="https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=600&q=80")
        elif image_url:
            final_img = image_url
        else:
            final_img = "https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=600&q=80"

        # Assign nearest registered shelter
        all_shelters = Shelter.query.all()
        assigned_shelter = find_nearest_shelter(latitude, longitude, all_shelters)

        rescue = RescueReport(
            user_id=session.get('user_id'),
            reporter_name=reporter_name,
            reporter_phone=reporter_phone,
            reporter_email=reporter_email,
            report_type=report_type,
            urgency=urgency,
            animal_type=animal_type,
            description=description,
            image_url=final_img,
            location_address=location_address,
            landmark=landmark,
            city='Mumbai',
            latitude=latitude,
            longitude=longitude,
            assigned_shelter_id=assigned_shelter.id if assigned_shelter else None,
            status='reported'
        )
        db.session.add(rescue)
        db.session.commit()

        # Create initial log entry
        log_entry = RescueUpdateLog(
            rescue_id=rescue.id,
            status_badge="Emergency Reported",
            note=f"Report received. Nearest shelter ({assigned_shelter.name if assigned_shelter else 'General Control Room'}) notified with GPS coordinates.",
            updated_by="PawConnect Dispatch Engine"
        )
        db.session.add(log_entry)
        db.session.commit()

        flash(f"Emergency report #{rescue.id} logged! Rescue team is alerted.", "success")
        return redirect(url_for('track_rescue', rescue_id=rescue.id))

    return render_template('rescue/report.html')


@app.route('/rescue/track/<int:rescue_id>')
def track_rescue(rescue_id):
    report = RescueReport.query.get_or_404(rescue_id)
    return render_template('rescue/track.html', report=report)


@app.route('/rescue/list')
def rescue_list():
    rescues = RescueReport.query.order_by(RescueReport.created_at.desc()).all()
    return render_template('rescue/list.html', rescues=rescues)


# ==============================================================================
# 5. AI MODULE - PAWBUDDY (4 CAPABILITIES)
# ==============================================================================
@app.route('/pawbuddy')
@app.route('/pawbuddy/studio')
def pawbuddy_studio():
    return render_template('pawbuddy/ai_studio.html')


@app.route('/api/pawbuddy/chat', methods=['POST'])
def api_pawbuddy_chat():
    data = request.get_json() or {}
    message = data.get('message', '').strip()
    if not message:
        return jsonify({'reply': 'Please type a message or ask a question!', 'type': 'error'})

    response = pawbuddy.respond(message)
    return jsonify(response)


@app.route('/api/pawbuddy/recommend', methods=['POST'])
def api_pawbuddy_recommend():
    data = request.get_json() or {}
    scored_matches = pawbuddy.match_pets(data)
    return jsonify({'results': scored_matches})


# ==============================================================================
# 6. SHELTER & NGO COMMAND CENTER
# ==============================================================================
@app.route('/shelter/dashboard')
@shelter_required
def shelter_dashboard():
    shelter = Shelter.query.filter_by(user_id=session.get('user_id')).first() or Shelter.query.first()
    
    pets = Pet.query.filter_by(shelter_id=shelter.id).order_by(Pet.created_at.desc()).all() if shelter else Pet.query.all()
    adoption_requests = AdoptionRequest.query.order_by(AdoptionRequest.created_at.desc()).all()
    rescues = RescueReport.query.order_by(RescueReport.created_at.desc()).all()

    return render_template(
        'shelter/dashboard.html',
        shelter=shelter,
        pets=pets,
        adoption_requests=adoption_requests,
        rescues=rescues
    )


@app.route('/shelter/adoption/status/<int:request_id>', methods=['POST'])
@shelter_required
def update_adoption_status(request_id):
    req = AdoptionRequest.query.get_or_404(request_id)
    new_status = request.form.get('status', req.status)
    req.status = new_status
    
    # If approved, update pet status to pending or adopted
    if new_status == 'completed':
        req.pet.status = 'adopted'
    elif new_status == 'approved':
        req.pet.status = 'pending'

    db.session.commit()
    flash(f"Adoption request #{req.id} updated to '{new_status}'.", "success")
    return redirect(url_for('shelter_dashboard'))


@app.route('/shelter/rescue/<int:rescue_id>', methods=['GET', 'POST'])
@shelter_required
def shelter_rescue_detail(rescue_id):
    rescue = RescueReport.query.get_or_404(rescue_id)
    
    if request.method == 'POST':
        new_status = request.form.get('status', rescue.status)
        status_badge = request.form.get('status_badge', 'Status Update')
        note = request.form.get('note', '')

        rescue.status = new_status
        log = RescueUpdateLog(
            rescue_id=rescue.id,
            status_badge=status_badge,
            note=note,
            updated_by=session.get('user_name', 'Shelter Responder')
        )
        db.session.add(log)
        db.session.commit()

        flash("Rescue mission status and treatment log updated successfully.", "success")
        return redirect(url_for('track_rescue', rescue_id=rescue.id))

    return render_template('shelter/rescue_detail.html', rescue=rescue)


# ==============================================================================
# 7. FUTURE SCOPE: SHELTER FINDER, LOST & FOUND, DONATIONS
# ==============================================================================
@app.route('/shelters/map')
def shelters_map():
    shelters = Shelter.query.all()
    shelters_json = json.dumps([s.to_dict() for s in shelters])
    return render_template('future_scope/shelters_map.html', shelters=shelters, shelters_json=shelters_json)


@app.route('/lost-found')
def lost_found_list():
    lost_pets = LostFoundPet.query.order_by(LostFoundPet.created_at.desc()).all()
    return render_template('future_scope/lost_found.html', lost_pets=lost_pets)


@app.route('/lost-found/post', methods=['POST'])
def post_lost_found():
    report_type = request.form.get('report_type', 'Lost')
    pet_name = request.form.get('pet_name', '')
    species = request.form.get('species', 'Dog')
    color = request.form.get('color', '')
    last_seen_location = request.form.get('last_seen_location', '')
    last_seen_date = request.form.get('last_seen_date', '')
    contact_name = request.form.get('contact_name', '')
    contact_phone = request.form.get('contact_phone', '')
    description = request.form.get('description', '')

    # Handle image file upload directly
    image_file = request.files.get('pet_image_file')
    if image_file and image_file.filename != '':
        final_img = handle_file_upload(image_file, default_url="https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=400&q=80")
    else:
        final_img = "https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=400&q=80"

    lost_pet = LostFoundPet(
        report_type=report_type,
        pet_name=pet_name,
        species=species,
        color=color,
        last_seen_location=last_seen_location,
        last_seen_date=last_seen_date,
        contact_name=contact_name,
        contact_phone=contact_phone,
        description=description,
        image_url=final_img
    )
    db.session.add(lost_pet)
    db.session.commit()

    flash(f"Notice for '{pet_name or species}' published to the community board.", "success")
    return redirect(url_for('lost_found_list'))


@app.route('/donate')
def donate_page():
    return render_template('future_scope/donate.html')


@app.route('/donate/process', methods=['POST'])
def donate_process():
    donor_name = request.form.get('donor_name', 'Kind Supporter')
    donor_email = request.form.get('donor_email', 'donor@example.com')
    amount = float(request.form.get('amount', 500.0))
    purpose = request.form.get('purpose', 'Emergency Rescue & Surgeries')

    txn_id = f"TXN-PAW-{uuid.uuid4().hex[:8].upper()}"
    donation = Donation(
        donor_name=donor_name,
        donor_email=donor_email,
        amount=amount,
        purpose=purpose,
        transaction_id=txn_id,
        payment_status="Completed"
    )
    db.session.add(donation)
    db.session.commit()

    flash(f"❤️ Thank you, {donor_name}! Your contribution of ₹{amount:,.0f} for {purpose} was received (Ref: {txn_id}).", "success")
    return redirect(url_for('donate_page'))


# ==============================================================================
# 8. APP INITIALIZATION & MAIN RUNNER
# ==============================================================================
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    port = int(os.environ.get('PORT', 5000))
    print(f"🚀 PawConnect is running on http://127.0.0.1:{port}")
    app.run(host='0.0.0.0', port=port, debug=True)
