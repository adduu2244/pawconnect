from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    phone = db.Column(db.String(30), nullable=True)
    address = db.Column(db.String(255), nullable=True)
    city = db.Column(db.String(100), default='Mumbai')
    role = db.Column(db.String(20), default='user')  # 'user', 'shelter', 'admin'
    avatar_url = db.Column(db.String(255), default='https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?auto=format&fit=crop&w=150&q=80')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    shelters = db.relationship('Shelter', backref='owner', lazy=True)
    adoption_requests = db.relationship('AdoptionRequest', backref='user', lazy=True)
    rescue_reports = db.relationship('RescueReport', backref='reporter', lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'city': self.city,
            'role': self.role,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M') if self.created_at else None
        }


class Shelter(db.Model):
    __tablename__ = 'shelters'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    name = db.Column(db.String(150), nullable=False)
    contact_person = db.Column(db.String(100), nullable=True)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(30), nullable=False)
    address = db.Column(db.String(255), nullable=False)
    city = db.Column(db.String(100), default='Mumbai')
    state = db.Column(db.String(100), default='Maharashtra')
    latitude = db.Column(db.Float, nullable=True)
    longitude = db.Column(db.Float, nullable=True)
    service_areas = db.Column(db.String(255), default='Mumbai & Suburbs')
    capacity = db.Column(db.Integer, default=50)
    current_occupancy = db.Column(db.Integer, default=20)
    verified = db.Column(db.Boolean, default=True)
    description = db.Column(db.Text, nullable=True)
    image_url = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    pets = db.relationship('Pet', backref='shelter', lazy=True)
    assigned_rescues = db.relationship('RescueReport', backref='assigned_shelter', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'contact_person': self.contact_person,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'city': self.city,
            'state': self.state,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'service_areas': self.service_areas,
            'capacity': self.capacity,
            'current_occupancy': self.current_occupancy,
            'verified': self.verified,
            'description': self.description,
            'image_url': self.image_url
        }


class Pet(db.Model):
    __tablename__ = 'pets'
    
    id = db.Column(db.Integer, primary_key=True)
    shelter_id = db.Column(db.Integer, db.ForeignKey('shelters.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    species = db.Column(db.String(50), nullable=False)  # Dog, Cat, Bird, Rabbit, Other
    breed = db.Column(db.String(100), nullable=False)
    age_years = db.Column(db.Integer, default=1)
    age_months = db.Column(db.Integer, default=0)
    gender = db.Column(db.String(20), nullable=False)  # Male, Female
    size = db.Column(db.String(30), default='Medium')  # Small, Medium, Large
    color = db.Column(db.String(50), nullable=True)
    description = db.Column(db.Text, nullable=False)
    vaccination_status = db.Column(db.String(50), default='Fully Vaccinated')  # Fully Vaccinated, Partially Vaccinated, Not Vaccinated
    medical_history = db.Column(db.Text, nullable=True)
    special_needs = db.Column(db.String(255), default='None')
    good_with_kids = db.Column(db.Boolean, default=True)
    good_with_pets = db.Column(db.Boolean, default=True)
    energy_level = db.Column(db.String(30), default='Moderate')  # Low, Moderate, High
    status = db.Column(db.String(30), default='available')  # available, pending, adopted
    image_url = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    adoption_requests = db.relationship('AdoptionRequest', backref='pet', lazy=True)

    @property
    def age_display(self):
        parts = []
        if self.age_years > 0:
            parts.append(f"{self.age_years} yr{'s' if self.age_years > 1 else ''}")
        if self.age_months > 0:
            parts.append(f"{self.age_months} mo{'s' if self.age_months > 1 else ''}")
        return " ".join(parts) if parts else "Under 1 mo"

    def to_dict(self):
        return {
            'id': self.id,
            'shelter_id': self.shelter_id,
            'shelter_name': self.shelter.name if self.shelter else 'Rescue Shelter',
            'name': self.name,
            'species': self.species,
            'breed': self.breed,
            'age_years': self.age_years,
            'age_months': self.age_months,
            'age_display': self.age_display,
            'gender': self.gender,
            'size': self.size,
            'color': self.color,
            'description': self.description,
            'vaccination_status': self.vaccination_status,
            'medical_history': self.medical_history,
            'special_needs': self.special_needs,
            'good_with_kids': self.good_with_kids,
            'good_with_pets': self.good_with_pets,
            'energy_level': self.energy_level,
            'status': self.status,
            'image_url': self.image_url,
            'created_at': self.created_at.strftime('%Y-%m-%d') if self.created_at else None
        }


class AdoptionRequest(db.Model):
    __tablename__ = 'adoption_requests'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    pet_id = db.Column(db.Integer, db.ForeignKey('pets.id'), nullable=False)
    
    # Form details
    full_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(30), nullable=False)
    address = db.Column(db.String(255), nullable=False)
    city = db.Column(db.String(100), default='Mumbai')
    housing_type = db.Column(db.String(50), default='Apartment')  # Apartment, Independent House, Villa
    has_yard = db.Column(db.Boolean, default=False)
    other_pets = db.Column(db.String(255), default='None')
    pet_experience_years = db.Column(db.Integer, default=0)
    daily_hours_alone = db.Column(db.Integer, default=4)
    reason = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(30), default='pending')  # pending, under_review, approved, rejected, completed
    shelter_notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'pet_id': self.pet_id,
            'pet_name': self.pet.name if self.pet else None,
            'pet_species': self.pet.species if self.pet else None,
            'pet_image': self.pet.image_url if self.pet else None,
            'full_name': self.full_name,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'city': self.city,
            'housing_type': self.housing_type,
            'has_yard': self.has_yard,
            'other_pets': self.other_pets,
            'pet_experience_years': self.pet_experience_years,
            'daily_hours_alone': self.daily_hours_alone,
            'reason': self.reason,
            'status': self.status,
            'shelter_notes': self.shelter_notes,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M') if self.updated_at else None
        }


class RescueReport(db.Model):
    __tablename__ = 'rescue_reports'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    
    # Reporter details
    reporter_name = db.Column(db.String(120), nullable=False)
    reporter_phone = db.Column(db.String(30), nullable=False)
    reporter_email = db.Column(db.String(120), nullable=True)
    
    # Rescue Incident details
    report_type = db.Column(db.String(50), nullable=False)  # Injured Animal, Abandoned Animal, Stray in Danger, Cruelty
    urgency = db.Column(db.String(30), default='medium')   # low, medium, high, critical
    animal_type = db.Column(db.String(50), default='Dog')  # Dog, Cat, Cow, Bird, Other
    description = db.Column(db.Text, nullable=False)
    image_url = db.Column(db.String(255), nullable=True)
    
    # Location
    location_address = db.Column(db.String(255), nullable=False)
    landmark = db.Column(db.String(150), nullable=True)
    city = db.Column(db.String(100), default='Mumbai')
    latitude = db.Column(db.Float, nullable=True)
    longitude = db.Column(db.Float, nullable=True)
    
    # Status & Assignment
    assigned_shelter_id = db.Column(db.Integer, db.ForeignKey('shelters.id'), nullable=True)
    status = db.Column(db.String(40), default='reported')  # reported, under_review, dispatched, rescued, sheltered, closed
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationship to update logs
    updates = db.relationship('RescueUpdateLog', backref='rescue_report', cascade='all, delete-orphan', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'reporter_name': self.reporter_name,
            'reporter_phone': self.reporter_phone,
            'report_type': self.report_type,
            'urgency': self.urgency,
            'animal_type': self.animal_type,
            'description': self.description,
            'image_url': self.image_url,
            'location_address': self.location_address,
            'landmark': self.landmark,
            'city': self.city,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'assigned_shelter': self.assigned_shelter.name if self.assigned_shelter else 'Nearby NGO Team',
            'assigned_shelter_phone': self.assigned_shelter.phone if self.assigned_shelter else '+91 98201 23456',
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M') if self.updated_at else None
        }


class RescueUpdateLog(db.Model):
    __tablename__ = 'rescue_update_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    rescue_id = db.Column(db.Integer, db.ForeignKey('rescue_reports.id'), nullable=False)
    status_badge = db.Column(db.String(50), nullable=False)
    note = db.Column(db.Text, nullable=False)
    updated_by = db.Column(db.String(100), default='PawConnect Dispatcher')
    image_url = db.Column(db.String(255), nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)


class LostFoundPet(db.Model):
    __tablename__ = 'lost_found_pets'
    
    id = db.Column(db.Integer, primary_key=True)
    report_type = db.Column(db.String(20), nullable=False)  # 'Lost' or 'Found'
    pet_name = db.Column(db.String(100), nullable=True)
    species = db.Column(db.String(50), nullable=False)
    breed = db.Column(db.String(100), nullable=True)
    color = db.Column(db.String(50), nullable=True)
    last_seen_location = db.Column(db.String(255), nullable=False)
    last_seen_date = db.Column(db.String(50), nullable=False)
    contact_name = db.Column(db.String(100), nullable=False)
    contact_phone = db.Column(db.String(30), nullable=False)
    description = db.Column(db.Text, nullable=False)
    image_url = db.Column(db.String(255), nullable=True)
    status = db.Column(db.String(30), default='Active')  # Active, Reunited, Closed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Donation(db.Model):
    __tablename__ = 'donations'
    
    id = db.Column(db.Integer, primary_key=True)
    donor_name = db.Column(db.String(120), nullable=False)
    donor_email = db.Column(db.String(120), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    currency = db.Column(db.String(10), default='INR')
    purpose = db.Column(db.String(100), default='Emergency Rescue & Medical Care')
    shelter_id = db.Column(db.Integer, db.ForeignKey('shelters.id'), nullable=True)
    transaction_id = db.Column(db.String(100), nullable=False)
    payment_status = db.Column(db.String(30), default='Completed')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
