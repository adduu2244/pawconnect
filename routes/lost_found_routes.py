import os
import uuid
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, current_app
from werkzeug.utils import secure_filename
from models import db, LostFoundPet

lost_found_bp = Blueprint('lost_found', __name__)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'png', 'jpg', 'jpeg', 'webp', 'gif'}

@lost_found_bp.route('/lost-found')
def list_reports():
    report_type = request.args.get('type', 'All').capitalize()
    species = request.args.get('species', 'All')
    location_q = request.args.get('location', '').strip()

    query = LostFoundPet.query

    if report_type in ['Lost', 'Found']:
        query = query.filter_by(report_type=report_type)

    if species != 'All' and species:
        query = query.filter_by(species=species)

    if location_q:
        query = query.filter(LostFoundPet.location.ilike(f"%{location_q}%"))

    reports = query.order_by(LostFoundPet.created_at.desc()).all()
    return render_template('lost_found.html', reports=reports, current_type=report_type, current_species=species, location_q=location_q)


@lost_found_bp.route('/lost-found/report', methods=['POST'])
def submit_report():
    report_type = request.form.get('report_type', 'Lost')
    pet_name = request.form.get('pet_name', '').strip()
    species = request.form.get('species', 'Dog')
    breed = request.form.get('breed', '').strip()
    gender = request.form.get('gender', 'Unknown')
    age = request.form.get('age', '').strip()
    location = request.form.get('location', '').strip()
    date_reported = request.form.get('date_reported', '').strip()
    description = request.form.get('description', '').strip()
    contact_information = request.form.get('contact_information', '').strip()

    if not location or not date_reported or not description or not contact_information:
        flash("Please fill in all required fields.", "danger")
        return redirect(url_for('lost_found.list_reports'))

    # Handle image upload
    file = request.files.get('image')
    image_path = "https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=600&q=80"
    if file and file.filename != '' and allowed_file(file.filename):
        ext = file.filename.rsplit('.', 1)[1].lower()
        unique_name = f"lostfound_{uuid.uuid4().hex[:10]}.{ext}"
        upload_dir = os.path.join(current_app.static_folder, 'uploads')
        os.makedirs(upload_dir, exist_ok=True)
        file.save(os.path.join(upload_dir, unique_name))
        image_path = f"/static/uploads/{unique_name}"

    report = LostFoundPet(
        user_id=session.get('user_id'),
        report_type=report_type,
        pet_name=pet_name or (f"{report_type} {species}"),
        species=species,
        breed=breed,
        gender=gender,
        age=age,
        location=location,
        date_reported=date_reported,
        description=description,
        image=image_path,
        contact_information=contact_information,
        status='Active'
    )
    db.session.add(report)
    db.session.commit()

    flash(f"Thank you! Your {report_type} Pet notice has been published on the community board.", "success")
    return redirect(url_for('lost_found.list_reports'))
