import os
from flask import Flask, render_template
from config import Config
from models import db, Pet, AdoptionRequest, LostFoundPet, AnimalReport, NearbyPlace
from services.pet_service import PetService

from routes.auth_routes import auth_bp
from routes.pet_routes import pet_bp
from routes.adoption_routes import adoption_bp
from routes.lost_found_routes import lost_found_bp
from routes.report_routes import report_bp
from routes.nearby_routes import nearby_bp
from routes.profile_routes import profile_bp

def create_app(config_override=None):
    app = Flask(__name__)
    app.config.from_object(Config)
    if config_override:
        app.config.update(config_override)

    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    db.init_app(app)

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(pet_bp)
    app.register_blueprint(adoption_bp)
    app.register_blueprint(lost_found_bp)
    app.register_blueprint(report_bp)
    app.register_blueprint(nearby_bp)
    app.register_blueprint(profile_bp)

    @app.route('/')
    def home():
        # Exactly 3 featured adoptable pets on the home page (Bruno, Oliver, Sunny)
        featured_pets = PetService.get_featured_pets(3)
        stats = {
            'pets_available': Pet.query.filter_by(availability='Available').count(),
            'adoptions_completed': AdoptionRequest.query.filter_by(status='Approved').count(),
            'lost_reunited': LostFoundPet.query.count(),
            'places_count': NearbyPlace.query.count()
        }
        return render_template('index.html', featured_pets=featured_pets, stats=stats)

    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('base.html', not_found=True), 404

    return app

app = create_app()

def initialize_database():
    with app.app_context():
        db.create_all()
        # Auto-seed if database has 0 pets
        if Pet.query.count() == 0:
            from seed_data import seed_database
            seed_database()

initialize_database()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"🚀 PawConnect is running on http://127.0.0.1:{port}")
    app.run(host='0.0.0.0', port=port, debug=True)
