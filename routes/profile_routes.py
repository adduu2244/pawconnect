from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from routes import login_required
from models import db, User, AdoptionRequest, LostFoundPet, AnimalReport

profile_bp = Blueprint('profile', __name__)

@profile_bp.route('/profile')
@login_required
def view_profile():
    user = User.query.get_or_404(session['user_id'])
    
    # Quick statistics
    adoptions_count = AdoptionRequest.query.filter_by(user_id=user.user_id).count()
    lost_count = LostFoundPet.query.filter_by(user_id=user.user_id, report_type='Lost').count()
    found_count = LostFoundPet.query.filter_by(user_id=user.user_id, report_type='Found').count()
    reports_count = AnimalReport.query.filter_by(user_id=user.user_id).count()

    recent_adoptions = AdoptionRequest.query.filter_by(user_id=user.user_id).order_by(AdoptionRequest.created_at.desc()).limit(5).all()

    stats = {
        'adoptions': adoptions_count,
        'lost': lost_count,
        'found': found_count,
        'reports': reports_count
    }

    return render_template('profile.html', user=user, stats=stats, recent_adoptions=recent_adoptions)


@profile_bp.route('/profile/edit', methods=['POST'])
@login_required
def edit_profile():
    user = User.query.get_or_404(session['user_id'])
    name = request.form.get('name', '').strip()
    phone = request.form.get('phone', '').strip()
    address = request.form.get('address', '').strip()

    if not name:
        flash("Name cannot be empty.", "danger")
        return redirect(url_for('profile.view_profile'))

    user.name = name
    user.phone = phone
    user.address = address
    db.session.commit()

    session['user_name'] = user.name
    flash("Profile updated successfully!", "success")
    return redirect(url_for('profile.view_profile'))


@profile_bp.route('/profile/password', methods=['POST'])
@login_required
def change_password():
    user = User.query.get_or_404(session['user_id'])
    current_pass = request.form.get('current_password', '')
    new_pass = request.form.get('new_password', '')
    confirm_pass = request.form.get('confirm_password', '')

    if not user.check_password(current_pass):
        flash("Current password is incorrect.", "danger")
        return redirect(url_for('profile.view_profile'))

    if new_pass != confirm_pass:
        flash("New passwords do not match.", "danger")
        return redirect(url_for('profile.view_profile'))

    if len(new_pass) < 6:
        flash("Password must be at least 6 characters long.", "danger")
        return redirect(url_for('profile.view_profile'))

    user.set_password(new_pass)
    db.session.commit()

    flash("Password changed successfully!", "success")
    return redirect(url_for('profile.view_profile'))
