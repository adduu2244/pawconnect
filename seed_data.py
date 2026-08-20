import os
import json
from flask import Flask
from config import Config
from models import db, User, Shelter, Pet, AdoptionRequest, RescueReport, RescueUpdateLog, LostFoundPet, Donation

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    return app

def seed():
    app = create_app()
    with app.app_context():
        print("Dropping existing tables and creating fresh database...")
        db.drop_all()
        db.create_all()

        print("Seeding Users...")
        # 1. Users
        user1 = User(
            name="Aarav Sharma",
            email="user@pawconnect.org",
            phone="+91 98200 11223",
            address="A-402, Sea Green Apts, Juhu",
            city="Mumbai",
            role="user"
        )
        user1.set_password("user123")

        shelter_user = User(
            name="YODA NGO Coordinator",
            email="shelter@pawconnect.org",
            phone="+91 98201 99887",
            address="Mahalaxmi Racecourse Compound",
            city="Mumbai",
            role="shelter"
        )
        shelter_user.set_password("shelter123")

        admin_user = User(
            name="PawConnect Admin",
            email="admin@pawconnect.org",
            phone="+91 98199 00000",
            address="Amity University Campus, Panvel",
            city="Mumbai",
            role="admin"
        )
        admin_user.set_password("admin123")

        db.session.add_all([user1, shelter_user, admin_user])
        db.session.commit()

        print("Seeding Shelters...")
        # 2. Shelters
        s1 = Shelter(
            user_id=shelter_user.id,
            name="Youth Organization in Defence of Animals (YODA)",
            contact_person="Priya Merchant",
            email="contact@yodaindia.org",
            phone="+91 98201 23456",
            address="Subhash Nagar, Khar West",
            city="Mumbai",
            state="Maharashtra",
            latitude=19.0688,
            longitude=72.8360,
            capacity=60,
            current_occupancy=28,
            verified=True,
            description="Dedicated animal hospital, sterilisation clinic, and adoption shelter in Western Mumbai."
        )

        s2 = Shelter(
            name="Bombay Society for Prevention of Cruelty to Animals (BSPCA)",
            contact_person="Dr. S. K. Deshmukh",
            email="hospital@bspca.org",
            phone="+91 22 2413 7518",
            address="Dr. S. S. Rao Road, Parel",
            city="Mumbai",
            state="Maharashtra",
            latitude=19.0028,
            longitude=72.8423,
            capacity=150,
            current_occupancy=85,
            verified=True,
            description="Historic 24/7 charitable veterinary hospital with specialized ICU and ambulance fleet."
        )

        s3 = Shelter(
            name="Animals Matter to Me (AMTM)",
            contact_person="Ganesh Nayak",
            email="help@amtmindia.org",
            phone="+91 99677 95660",
            address="Charkop Naka, Malad West",
            city="Mumbai",
            state="Maharashtra",
            latitude=19.1994,
            longitude=72.8248,
            capacity=80,
            current_occupancy=42,
            verified=True,
            description="Comprehensive rescue sanctuary, hydrotherapy clinic, and animal sanctuary."
        )

        s4 = Shelter(
            name="World For All Animal Care",
            contact_person="Taronish Bulsara",
            email="adoptions@worldforall.co",
            phone="+91 98200 01122",
            address="Andheri East",
            city="Mumbai",
            state="Maharashtra",
            latitude=19.1136,
            longitude=72.8697,
            capacity=50,
            current_occupancy=25,
            verified=True,
            description="Leading adoption network specializing in Indie pup and kitten rehoming."
        )

        db.session.add_all([s1, s2, s3, s4])
        db.session.commit()

        print("Seeding Pets...")
        # 3. Pets
        pets = [
            Pet(
                shelter_id=s1.id,
                name="Bruno",
                species="Dog",
                breed="Indie / Indian Pariah",
                age_years=1,
                age_months=6,
                gender="Male",
                size="Medium",
                color="Fawn & White",
                description="Bruno is an energetic, extremely affectionate Indie dog rescued from an active construction zone in Bandra. He is leash-trained, friendly with other dogs, and loves morning jogs!",
                vaccination_status="Fully Vaccinated",
                medical_history="Sterilized, Rabies + 7-in-1 combo vaccines completed. Regular tick & flea preventative given.",
                special_needs="None",
                good_with_kids=True,
                good_with_pets=True,
                energy_level="High",
                status="available",
                image_url="https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=600&q=80"
            ),
            Pet(
                shelter_id=s1.id,
                name="Mimi",
                species="Cat",
                breed="Domestic Short Hair / Calico",
                age_years=0,
                age_months=8,
                gender="Female",
                size="Small",
                color="Calico (Tricolor)",
                description="Mimi is a gentle, purring calico kitten found orphaned during monsoon showers. She is litter-trained, loves gentle chin scratches, and adapts wonderfully to apartment life.",
                vaccination_status="Fully Vaccinated",
                medical_history="Spayed, Tricat vaccine done, dewormed monthly.",
                special_needs="None",
                good_with_kids=True,
                good_with_pets=True,
                energy_level="Moderate",
                status="available",
                image_url="https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?auto=format&fit=crop&w=600&q=80"
            ),
            Pet(
                shelter_id=s2.id,
                name="Leo",
                species="Dog",
                breed="Golden Retriever Mix",
                age_years=2,
                age_months=0,
                gender="Male",
                size="Large",
                color="Golden Cream",
                description="Leo was surrendered due to his owner's overseas relocation. He is gentle, well-mannered, and great with children and first-time dog owners.",
                vaccination_status="Fully Vaccinated",
                medical_history="Fully vaccinated up to date. Microchipped.",
                special_needs="None",
                good_with_kids=True,
                good_with_pets=True,
                energy_level="Moderate",
                status="available",
                image_url="https://images.unsplash.com/photo-1552053831-71594a27632d?auto=format&fit=crop&w=600&q=80"
            ),
            Pet(
                shelter_id=s3.id,
                name="Daisy",
                species="Dog",
                breed="Beagle Mix",
                age_years=1,
                age_months=2,
                gender="Female",
                size="Small",
                color="Tricolor",
                description="Daisy is a playful, curious little pup who loves sniffing games and chew toys. Perfect for lively households ready for lots of playtime.",
                vaccination_status="Fully Vaccinated",
                medical_history="Spayed, DHPPiL vaccines complete.",
                special_needs="None",
                good_with_kids=True,
                good_with_pets=True,
                energy_level="High",
                status="available",
                image_url="https://images.unsplash.com/photo-1537151608828-ea2b11777ee8?auto=format&fit=crop&w=600&q=80"
            ),
            Pet(
                shelter_id=s4.id,
                name="Shadow",
                species="Cat",
                breed="Bombay Black Cat",
                age_years=1,
                age_months=0,
                gender="Male",
                size="Small",
                color="Sleek Jet Black",
                description="Shadow has captivating amber eyes and a quiet, graceful demeanor. He enjoys lounging by sunny windows and curled up beside you while you work.",
                vaccination_status="Fully Vaccinated",
                medical_history="Neutered, anti-rabies, dewormed.",
                special_needs="None",
                good_with_kids=True,
                good_with_pets=False,
                energy_level="Low",
                status="available",
                image_url="https://images.unsplash.com/photo-1518791841217-8f162f1e1131?auto=format&fit=crop&w=600&q=80"
            ),
            Pet(
                shelter_id=s2.id,
                name="Rocky",
                species="Dog",
                breed="Labrador Retriever",
                age_years=3,
                age_months=0,
                gender="Male",
                size="Large",
                color="Chocolate Brown",
                description="Rocky was rescued from an abusive tethering situation. He has made a full emotional recovery and is looking for a patient, loving forever family.",
                vaccination_status="Fully Vaccinated",
                medical_history="Sterilized, skin fully healed, excellent physical health.",
                special_needs="None",
                good_with_kids=True,
                good_with_pets=True,
                energy_level="Moderate",
                status="available",
                image_url="https://images.unsplash.com/photo-1587300003388-59208cc962cb?auto=format&fit=crop&w=600&q=80"
            ),
            Pet(
                shelter_id=s1.id,
                name="Coco",
                species="Rabbit",
                breed="Holland Lop",
                age_years=0,
                age_months=10,
                gender="Female",
                size="Small",
                color="White & Grey",
                description="Coco is a calm, indoor litter-trained bunny who loves crunchy carrots, romaine lettuce, and quiet indoor spaces.",
                vaccination_status="Fully Vaccinated",
                medical_history="Spayed, healthy dental and digestive checks.",
                special_needs="Needs indoor chew toys and Timothy hay.",
                good_with_kids=True,
                good_with_pets=False,
                energy_level="Low",
                status="available",
                image_url="https://images.unsplash.com/photo-1585110396000-c9ffd4e4b308?auto=format&fit=crop&w=600&q=80"
            ),
            Pet(
                shelter_id=s3.id,
                name="Rio",
                species="Bird",
                breed="Rescued Green Parakeet",
                age_years=1,
                age_months=0,
                gender="Male",
                size="Small",
                color="Vibrant Green",
                description="Rio was rescued after getting tangled in nylon kite string (manja). His wing was treated and he has recovered full mobility.",
                vaccination_status="Fully Vaccinated",
                medical_history="Wing rehabilitation completed, clear aviarian vet certificate.",
                special_needs="Spacious flight aviary required.",
                good_with_kids=True,
                good_with_pets=False,
                energy_level="Moderate",
                status="available",
                image_url="/static/img/rio-parakeet.jpg"
            )
        ]

        db.session.add_all(pets)
        db.session.commit()

        print("Seeding Sample Adoption Request...")
        # 4. Adoption Request
        ar1 = AdoptionRequest(
            user_id=user1.id,
            pet_id=pets[0].id,
            full_name=user1.name,
            email=user1.email,
            phone=user1.phone,
            address=user1.address,
            city=user1.city,
            housing_type="Apartment",
            has_yard=True,
            other_pets="None",
            pet_experience_years=3,
            daily_hours_alone=4,
            reason="I have grown up with rescued dogs and now have a spacious home and work-from-home schedule to provide Bruno the care he deserves.",
            status="under_review",
            shelter_notes="Initial telephone check completed. Meeting scheduled for Saturday."
        )
        db.session.add(ar1)
        db.session.commit()

        print("Seeding Sample Rescue Reports...")
        # 5. Rescue Reports
        r1 = RescueReport(
            user_id=user1.id,
            reporter_name="Aarav Sharma",
            reporter_phone="+91 98200 11223",
            reporter_email="user@pawconnect.org",
            report_type="Injured Animal",
            urgency="high",
            animal_type="Dog",
            description="Found a young Indie dog with a bleeding front left paw near Link Road traffic signal. Animal is conscious but unable to bear weight.",
            image_url="https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=600&q=80",
            location_address="Link Road, near Infinity Mall Junction, Andheri West",
            landmark="Opposite Metro Pillar 142",
            city="Mumbai",
            latitude=19.1415,
            longitude=72.8311,
            assigned_shelter_id=s1.id,
            status="dispatched"
        )
        db.session.add(r1)
        db.session.commit()

        # Add update logs for rescue report
        u1 = RescueUpdateLog(
            rescue_id=r1.id,
            status_badge="Alert Received & Logged",
            note="Emergency alert received via PawConnect portal. Triage evaluated as High Priority.",
            updated_by="PawConnect Dispatch System"
        )
        u2 = RescueUpdateLog(
            rescue_id=r1.id,
            status_badge="Ambulance Dispatched",
            note="YODA Mobile Ambulance #4 dispatched with 2 paramedics and first-aid splints.",
            updated_by="YODA Control Room"
        )
        db.session.add_all([u1, u2])

        # 6. Lost & Found Pets
        lf1 = LostFoundPet(
            report_type="Lost",
            pet_name="Sheru",
            species="Dog",
            breed="Golden Indie",
            color="Light Fawn with white tail tip",
            last_seen_location="Carter Road Promenade, Bandra West",
            last_seen_date="2026-08-18",
            contact_name="Karan Oberoi",
            contact_phone="+91 98199 44332",
            description="Wearing a red nylon collar with a brass bell. Very gentle and friendly.",
            image_url="https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=400&q=80",
            status="Active"
        )
        db.session.add(lf1)

        # 7. Donation
        d1 = Donation(
            donor_name="Vikram Sethi",
            donor_email="vikram@example.com",
            amount=2500.0,
            currency="INR",
            purpose="Emergency Rescue & Surgeries",
            shelter_id=s1.id,
            transaction_id="TXN-PAW-2026-88910",
            payment_status="Completed"
        )
        db.session.add(d1)

        db.session.commit()
        print("Database seeded successfully with realistic data for PawConnect!")

if __name__ == '__main__':
    seed()
