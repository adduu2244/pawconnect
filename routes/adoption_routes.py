from flask import Blueprint, render_template, request, redirect, url_for, flash, session, abort
from routes import login_required
from models import db, Pet, User, AdoptionRequest
from services.adoption_service import AdoptionService

adoption_bp = Blueprint('adoption', __name__)

@adoption_bp.route('/adopt/apply/<int:pet_id>', methods=['GET', 'POST'])
def adoption_form(pet_id):
    pet = Pet.query.get_or_404(pet_id)

    # Check if pet is already adopted/unavailable
    if pet.availability.lower() == 'adopted':
        flash(f"Sorry, {pet.name} has already been adopted into a loving home.", "info")
        return redirect(url_for('pets.pet_details', pet_id=pet.pet_id))

    if request.method == 'POST':
        applicant_name = request.form.get('applicant_name', '').strip()
        email = request.form.get('email', '').strip().lower()
        phone = request.form.get('phone', '').strip()
        address = request.form.get('address', '').strip()
        housing_type = request.form.get('housing_type', 'Apartment')
        pet_experience = request.form.get('pet_experience', '1-3 years')
        family_members = request.form.get('family_members', '3')
        children = bool(int(request.form.get('children', 0)))
        other_pets = request.form.get('other_pets', 'None').strip()
        reason = request.form.get('reason', '').strip()
        additional_information = request.form.get('additional_information', '').strip()

        if not applicant_name or not email or not phone or not address or not reason:
            flash("Please fill in all required fields marked with *", "danger")
            return redirect(url_for('adoption.adoption_form', pet_id=pet.pet_id))

        user_id = session.get('user_id')
        if not user_id:
            user = User.query.filter_by(email=email).first()
            if not user:
                user = User(
                    name=applicant_name,
                    email=email,
                    phone=phone,
                    address=address
                )
                user.set_password('PawConnect2026')
                db.session.add(user)
                db.session.commit()
            user_id = user.user_id
            session['user_id'] = user.user_id
            session['user_name'] = user.name
            session['user_email'] = user.email

        req_data = {
            'applicant_name': applicant_name,
            'email': email,
            'phone': phone,
            'address': address,
            'housing_type': housing_type,
            'pet_experience': pet_experience,
            'family_members': family_members,
            'children': children,
            'other_pets': other_pets,
            'reason': reason,
            'additional_information': additional_information
        }

        new_req = AdoptionService.create_request(user_id=user_id, pet_id=pet.pet_id, data=req_data)

        flash(f"Your adoption request for {pet.name} has been submitted successfully! (Request ID: #REQ-{new_req.request_id:04d})", "success")
        return redirect(url_for('adoption.my_requests'))

    return render_template('adoption_form.html', pet=pet)


@adoption_bp.route('/requests')
@login_required
def my_requests():
    user_id = session['user_id']
    requests_list = AdoptionService.get_user_requests(user_id)
    return render_template('requests.html', requests=requests_list)


@adoption_bp.route('/requests/<int:request_id>')
@login_required
def request_details(request_id):
    req = AdoptionService.get_request_by_id(request_id)
    if not req or req.user_id != session['user_id']:
        flash("Request not found or access denied.", "danger")
        return redirect(url_for('adoption.my_requests'))
    return render_template('requests.html', requests=[req], single_view=True, target_req=req)
