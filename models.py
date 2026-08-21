from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    user_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    phone = db.Column(db.String(30), nullable=True)
    address = db.Column(db.String(255), nullable=True)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    adoption_requests = db.relationship('AdoptionRequest', backref='user', lazy=True, cascade='all, delete-orphan')
    lost_found_pets = db.relationship('LostFoundPet', backref='user', lazy=True)
    animal_reports = db.relationship('AnimalReport', backref='user', lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'user_id': self.user_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M') if self.created_at else None
        }


class Pet(db.Model):
    __tablename__ = 'pets'
    
    pet_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    species = db.Column(db.String(50), nullable=False)  # Dog, Cat, Bird, Rabbit, Other
    breed = db.Column(db.String(100), nullable=False)
    age_years = db.Column(db.Integer, default=1)
    age_months = db.Column(db.Integer, default=0)
    gender = db.Column(db.String(20), nullable=False)  # Male, Female
    size = db.Column(db.String(30), default='Medium')  # Small, Medium, Large
    energy_level = db.Column(db.String(30), default='Moderate')  # Calm, Moderate, Playful, High
    vaccination_status = db.Column(db.String(50), default='Fully Vaccinated')  # Fully Vaccinated, Partially Vaccinated, Up to date
    health_status = db.Column(db.String(100), default='Excellent')  # Excellent, Healthy, Special Care
    behaviour = db.Column(db.String(255), default='Friendly with family and other pets')
    description = db.Column(db.Text, nullable=False)
    image = db.Column(db.String(255), nullable=False)
    location = db.Column(db.String(100), default='Mumbai')
    availability = db.Column(db.String(30), default='Available')  # Available, Pending, Adopted
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    adoption_requests = db.relationship('AdoptionRequest', backref='pet', lazy=True, cascade='all, delete-orphan')

    @property
    def age_display(self):
        parts = []
        if self.age_years > 0:
            parts.append(f"{self.age_years} yr{'s' if self.age_years > 1 else ''}")
        if self.age_months > 0:
            parts.append(f"{self.age_months} mo{'s' if self.age_months > 1 else ''}")
        return " • ".join(parts) if parts else "Under 1 mo"

    def to_dict(self):
        return {
            'pet_id': self.pet_id,
            'name': self.name,
            'species': self.species,
            'breed': self.breed,
            'age_years': self.age_years,
            'age_months': self.age_months,
            'age_display': self.age_display,
            'gender': self.gender,
            'size': self.size,
            'energy_level': self.energy_level,
            'vaccination_status': self.vaccination_status,
            'health_status': self.health_status,
            'behaviour': self.behaviour,
            'description': self.description,
            'image': self.image,
            'location': self.location,
            'availability': self.availability,
            'created_at': self.created_at.strftime('%Y-%m-%d') if self.created_at else None
        }


class AdoptionRequest(db.Model):
    __tablename__ = 'adoption_requests'
    
    request_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    pet_id = db.Column(db.Integer, db.ForeignKey('pets.pet_id'), nullable=False)
    applicant_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(30), nullable=False)
    address = db.Column(db.String(255), nullable=False)
    housing_type = db.Column(db.String(50), default='Apartment')  # Apartment, Independent House, Villa
    pet_experience = db.Column(db.String(100), default='1-3 years')  # Beginner, 1-3 years, 5+ years
    family_members = db.Column(db.Integer, default=3)
    children = db.Column(db.Boolean, default=False)
    other_pets = db.Column(db.String(255), default='None')
    reason = db.Column(db.Text, nullable=False)
    additional_information = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(30), default='Pending')  # Pending, Approved, Rejected
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'request_id': self.request_id,
            'user_id': self.user_id,
            'pet_id': self.pet_id,
            'pet_name': self.pet.name if self.pet else None,
            'pet_species': self.pet.species if self.pet else None,
            'pet_breed': self.pet.breed if self.pet else None,
            'pet_image': self.pet.image if self.pet else None,
            'applicant_name': self.applicant_name,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'housing_type': self.housing_type,
            'pet_experience': self.pet_experience,
            'family_members': self.family_members,
            'children': self.children,
            'other_pets': self.other_pets,
            'reason': self.reason,
            'additional_information': self.additional_information,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M') if self.created_at else None
        }


class LostFoundPet(db.Model):
    __tablename__ = 'lost_found_pets'
    
    report_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=True)
    report_type = db.Column(db.String(20), nullable=False)  # 'Lost' or 'Found'
    pet_name = db.Column(db.String(100), nullable=True)
    species = db.Column(db.String(50), nullable=False)  # Dog, Cat, Bird, Rabbit, Other
    breed = db.Column(db.String(100), nullable=True)
    gender = db.Column(db.String(20), nullable=True)  # Male, Female, Unknown
    age = db.Column(db.String(50), nullable=True)
    location = db.Column(db.String(255), nullable=False)
    date_reported = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=False)
    image = db.Column(db.String(255), nullable=True)
    contact_information = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(30), default='Active')  # Active, Reunited
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'user_id': self.user_id,
            'report_type': self.report_type,
            'pet_name': self.pet_name,
            'species': self.species,
            'breed': self.breed,
            'gender': self.gender,
            'age': self.age,
            'location': self.location,
            'date_reported': self.date_reported,
            'description': self.description,
            'image': self.image,
            'contact_information': self.contact_information,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d') if self.created_at else None
        }


class AnimalReport(db.Model):
    __tablename__ = 'animal_reports'
    
    report_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=True)
    incident_type = db.Column(db.String(50), nullable=False)  # Injured, Abandoned, Stray in Danger, In Distress
    animal_type = db.Column(db.String(50), default='Dog')  # Dog, Cat, Cow, Bird, Other
    description = db.Column(db.Text, nullable=False)
    image = db.Column(db.String(255), nullable=True)
    location = db.Column(db.String(255), nullable=False)
    contact_information = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(30), default='Reported')  # Reported, Under Review, Rescued
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'user_id': self.user_id,
            'incident_type': self.incident_type,
            'animal_type': self.animal_type,
            'description': self.description,
            'image': self.image,
            'location': self.location,
            'contact_information': self.contact_information,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M') if self.created_at else None
        }


class NearbyPlace(db.Model):
    __tablename__ = 'nearby_places'
    
    place_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    type = db.Column(db.String(50), nullable=False)  # Animal Shelter, Veterinary Clinic, 24/7 Pet Hospital
    address = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(30), nullable=False)
    description = db.Column(db.Text, nullable=True)
    opening_hours = db.Column(db.String(100), default='9:00 AM - 7:00 PM')
    latitude = db.Column(db.Float, nullable=True)
    longitude = db.Column(db.Float, nullable=True)
    image = db.Column(db.String(255), nullable=True)

    def to_dict(self):
        return {
            'place_id': self.place_id,
            'name': self.name,
            'type': self.type,
            'address': self.address,
            'phone': self.phone,
            'description': self.description,
            'opening_hours': self.opening_hours,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'image': self.image
        }
