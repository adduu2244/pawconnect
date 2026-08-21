import os
import uuid
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, current_app
from models import db, AnimalReport

report_bp = Blueprint('reports', __name__)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'png', 'jpg', 'jpeg', 'webp', 'gif'}

@report_bp.route('/report-animal', methods=['GET', 'POST'])
def report_animal():
    if request.method == 'POST':
        incident_type = request.form.get('incident_type', 'Injured Animal')
        animal_type = request.form.get('animal_type', 'Dog')
        description = request.form.get('description', '').strip()
        location = request.form.get('location', '').strip()
        contact_information = request.form.get('contact_information', '').strip()

        if not description or not location or not contact_information:
            flash("Description, Location, and Contact Information are required.", "danger")
            return redirect(url_for('reports.report_animal'))

        # Photo upload
        file = request.files.get('image')
        image_path = "https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=600&q=80"
        if file and file.filename != '' and allowed_file(file.filename):
            ext = file.filename.rsplit('.', 1)[1].lower()
            unique_name = f"rescue_{uuid.uuid4().hex[:10]}.{ext}"
            upload_dir = os.path.join(current_app.static_folder, 'uploads')
            os.makedirs(upload_dir, exist_ok=True)
            file.save(os.path.join(upload_dir, unique_name))
            image_path = f"/static/uploads/{unique_name}"

        report = AnimalReport(
            user_id=session.get('user_id'),
            incident_type=incident_type,
            animal_type=animal_type,
            description=description,
            image=image_path,
            location=location,
            contact_information=contact_information,
            status='Reported'
        )
        db.session.add(report)
        db.session.commit()

        return render_template('report_animal.html', submitted=True, report_id=report.report_id, location=location)

    return render_template('report_animal.html', submitted=False)
