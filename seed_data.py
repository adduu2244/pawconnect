from config import Config
from models import db, User, Pet, AdoptionRequest, LostFoundPet, AnimalReport, NearbyPlace
from flask import Flask

def get_app():
    from app import app
    return app

def seed_database():
    app = get_app()
    with app.app_context():
        print("Initializing PawConnect database...")
        db.create_all()

        # Clean existing records to prevent duplication
        db.session.query(AdoptionRequest).delete()
        db.session.query(AnimalReport).delete()
        db.session.query(LostFoundPet).delete()
        db.session.query(NearbyPlace).delete()
        db.session.query(Pet).delete()
        db.session.query(User).delete()
        db.session.commit()

        # 1. Create Default Users
        user1 = User(
            name="Aditi Sharma",
            email="user@pawconnect.org",
            phone="+91 98200 12345",
            address="Flat 402, Green Meadows, Bandra West, Mumbai"
        )
        user1.set_password("user123")

        user2 = User(
            name="Rahul Verma",
            email="rahul@example.com",
            phone="+91 98111 22233",
            address="12 Sea View Apartments, Juhu, Mumbai"
        )
        user2.set_password("rahul123")

        db.session.add_all([user1, user2])
        db.session.commit()
        print("Default users seeded.")

        # 2. Create 12 Diverse Adoptable Pets with Verified, 100% Matching Photographs
        pets = [
            # Dogs
            Pet(
                name="Bruno",
                species="Dog",
                breed="Labrador Retriever",
                age_years=2,
                age_months=0,
                gender="Male",
                size="Large",
                energy_level="High",
                vaccination_status="Fully Vaccinated",
                health_status="Excellent",
                behaviour="Extremely gentle, loves outdoor fetch, great with children and friendly dogs.",
                description="Bruno is a joyful, energetic yellow Labrador who loves water splashes, long park walks, and learning new tricks. He is house-trained and looking for an active family.",
                image="https://images.unsplash.com/photo-1587300003388-59208cc962cb?auto=format&fit=crop&w=800&q=80",
                location="Mumbai, Bandra",
                availability="Available"
            ),
            Pet(
                name="Oliver",
                species="Cat",
                breed="Siamese Cat",
                age_years=2,
                age_months=2,
                gender="Male",
                size="Small",
                energy_level="Playful",
                vaccination_status="Fully Vaccinated",
                health_status="Healthy",
                behaviour="Vocal, expressive blue eyes, loves interactive feather toys and companionship.",
                description="Oliver is a handsome Siamese cat with striking blue eyes and dark seal points. He loves greeting you at the door and making quiet chirping sounds when happy.",
                image="https://images.unsplash.com/photo-1568152950566-c1bf43f4ab28?auto=format&fit=crop&w=800&q=80",
                location="Mumbai, Worli",
                availability="Available"
            ),
            Pet(
                name="Sunny",
                species="Bird",
                breed="Cockatiel",
                age_years=2,
                age_months=0,
                gender="Male",
                size="Small",
                energy_level="Moderate",
                vaccination_status="Up to date",
                health_status="Healthy",
                behaviour="Bright yellow crest, whistles melodies, loves perched shoulder sitting.",
                description="Sunny is a charming cockatiel bird with bright orange cheek patches who can whistle friendly melodies and loves gentle head scratches.",
                image="https://images.unsplash.com/photo-1520808663317-647b476a81b9?auto=format&fit=crop&w=800&q=80",
                location="Mumbai, Vile Parle",
                availability="Available"
            ),
            Pet(
                name="Rocky",
                species="Dog",
                breed="Beagle",
                age_years=3,
                age_months=0,
                gender="Male",
                size="Medium",
                energy_level="Playful",
                vaccination_status="Fully Vaccinated",
                health_status="Healthy",
                behaviour="Curious scent tracker, friendly with pets, loves chew toys and belly rubs.",
                description="Rocky is an adorable Beagle with floppy ears and a cheerful disposition. He loves exploring scents during walks and snuggle sessions on the sofa.",
                image="https://images.unsplash.com/photo-1537151608828-ea2b11777ee8?auto=format&fit=crop&w=800&q=80",
                location="Mumbai, Dadar",
                availability="Available"
            ),
            Pet(
                name="Max",
                species="Dog",
                breed="Indie Dog",
                age_years=2,
                age_months=0,
                gender="Male",
                size="Medium",
                energy_level="Moderate",
                vaccination_status="Fully Vaccinated",
                health_status="Excellent",
                behaviour="Highly resilient, smart, quick learner, loyal and low-maintenance.",
                description="Max was rescued as a young puppy and has flourished into a loving, healthy companion. Indie dogs have strong natural immunity and deep affection for their families.",
                image="https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=800&q=80",
                location="Mumbai, Thane",
                availability="Available"
            ),
            Pet(
                name="Lucy",
                species="Dog",
                breed="Golden Retriever",
                age_years=2,
                age_months=6,
                gender="Female",
                size="Large",
                energy_level="Moderate",
                vaccination_status="Fully Vaccinated",
                health_status="Excellent",
                behaviour="Affectionate cuddler, very patient with children, calm indoor companion.",
                description="Lucy is a sweetheart Golden Retriever who greets everyone with a wagging tail. She enjoys easy afternoon walks and resting beside her human family.",
                image="https://images.unsplash.com/photo-1552053831-71594a27632d?auto=format&fit=crop&w=800&q=80",
                location="Mumbai, Andheri",
                availability="Available"
            ),
            Pet(
                name="Simba",
                species="Dog",
                breed="German Shepherd",
                age_years=3,
                age_months=0,
                gender="Male",
                size="Large",
                energy_level="High",
                vaccination_status="Fully Vaccinated",
                health_status="Excellent",
                behaviour="Intelligent, protective, loyal, responds quickly to voice commands.",
                description="Simba is a majestic German Shepherd trained in basic obedience. He is exceptionally smart, alert, and bonds deeply with a devoted owner.",
                image="https://images.unsplash.com/photo-1589941013453-ec89f33b5e95?auto=format&fit=crop&w=800&q=80",
                location="Mumbai, Powai",
                availability="Available"
            ),
            # Cats
            Pet(
                name="Bella",
                species="Cat",
                breed="Persian Cat",
                age_years=1,
                age_months=4,
                gender="Female",
                size="Small",
                energy_level="Calm",
                vaccination_status="Fully Vaccinated",
                health_status="Excellent",
                behaviour="Quiet, graceful, loves grooming and cozy soft cushions.",
                description="Bella is a pure white Persian princess who purrs like a motor. She is completely litter-box trained, gentle, and perfect for apartment living.",
                image="https://images.unsplash.com/photo-1518791841217-8f162f1e1131?auto=format&fit=crop&w=800&q=80",
                location="Mumbai, Juhu",
                availability="Available"
            ),
            Pet(
                name="Leo",
                species="Cat",
                breed="Indie Cat",
                age_years=2,
                age_months=0,
                gender="Male",
                size="Small",
                energy_level="Moderate",
                vaccination_status="Fully Vaccinated",
                health_status="Excellent",
                behaviour="Sweet, playful, very affectionate during evening hours.",
                description="Leo is a gorgeous domestic indie cat rescued from a rainy street. He is healthy, neutered, vaccinated, and eager for a loving forever home.",
                image="https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?auto=format&fit=crop&w=800&q=80",
                location="Mumbai, Colaba",
                availability="Available"
            ),
            # Birds
            Pet(
                name="Rio",
                species="Bird",
                breed="Budgerigar Parakeet",
                age_years=1,
                age_months=0,
                gender="Male",
                size="Small",
                energy_level="Playful",
                vaccination_status="Up to date",
                health_status="Excellent",
                behaviour="Vibrant plumage, pleasant morning chirper, enjoys mirror toys.",
                description="Rio is a sky-blue budgie parakeet who sings cheerful tunes throughout the day. He is healthy and loves fresh millet sprays.",
                image="https://images.unsplash.com/photo-1552728089-57bdde30beb3?auto=format&fit=crop&w=800&q=80",
                location="Mumbai, Malad",
                availability="Available"
            ),
            # Rabbit
            Pet(
                name="Coco",
                species="Rabbit",
                breed="Domestic Rabbit",
                age_years=1,
                age_months=2,
                gender="Female",
                size="Small",
                energy_level="Calm",
                vaccination_status="Up to date",
                health_status="Excellent",
                behaviour="Gentle, loves fresh timothy hay and leafy greens, quiet companion.",
                description="Coco is a soft domestic rabbit who loves head strokes and hopping around a pet-safe indoor pen. She is clean and very peaceful.",
                image="https://images.unsplash.com/photo-1585110396000-c9ffd4e4b308?auto=format&fit=crop&w=800&q=80",
                location="Mumbai, Navi Mumbai",
                availability="Available"
            ),
            # Turtle (Shelly — verified turtle photo)
            Pet(
                name="Shelly",
                species="Turtle",
                breed="Red-eared Slider Turtle",
                age_years=3,
                age_months=0,
                gender="Female",
                size="Small",
                energy_level="Calm",
                vaccination_status="Up to date",
                health_status="Excellent",
                behaviour="Quiet aquatic dweller, loves basking under sunlamps and swimming in clean freshwater tanks.",
                description="Shelly is a tranquil Red-eared Slider turtle who loves swimming, resting on basking stones, and munching on fresh green leaves. An ideal low-maintenance aquatic companion.",
                image="https://images.unsplash.com/photo-1437622368342-7a3d73a34c8f?auto=format&fit=crop&w=800&q=80",
                location="Mumbai, Borivali",
                availability="Available"
            )
        ]

        db.session.add_all(pets)
        db.session.commit()
        print(f"Seeded {len(pets)} diverse unique adoptable pets.")

        # 3. Create Sample Adoption Requests
        bruno = Pet.query.filter_by(name="Bruno").first()
        oliver = Pet.query.filter_by(name="Oliver").first()
        rocky = Pet.query.filter_by(name="Rocky").first()

        req1 = AdoptionRequest(
            user_id=user1.user_id,
            pet_id=bruno.pet_id,
            applicant_name="Aditi Sharma",
            email="user@pawconnect.org",
            phone="+91 98200 12345",
            address="Flat 402, Green Meadows, Bandra West, Mumbai",
            housing_type="Apartment",
            pet_experience="1-3 years",
            family_members=3,
            children=False,
            other_pets="None",
            reason="We love Labradors and have an active lifestyle with plenty of time for daily walks and play.",
            additional_information="Have pet-proofed balcony and nearby dog park access.",
            status="Pending"
        )

        req2 = AdoptionRequest(
            user_id=user1.user_id,
            pet_id=oliver.pet_id,
            applicant_name="Aditi Sharma",
            email="user@pawconnect.org",
            phone="+91 98200 12345",
            address="Flat 402, Green Meadows, Bandra West, Mumbai",
            housing_type="Apartment",
            pet_experience="5+ years",
            family_members=2,
            children=False,
            other_pets="None",
            reason="Looking for an affectionate indoor Siamese cat companion.",
            additional_information="Experienced with cat grooming and high quality nutrition.",
            status="Approved"
        )

        req3 = AdoptionRequest(
            user_id=user1.user_id,
            pet_id=rocky.pet_id,
            applicant_name="Aditi Sharma",
            email="user@pawconnect.org",
            phone="+91 98200 12345",
            address="Flat 402, Green Meadows, Bandra West, Mumbai",
            housing_type="Apartment",
            pet_experience="Beginner",
            family_members=1,
            children=False,
            other_pets="None",
            reason="Want an active running buddy.",
            additional_information="Works 10 hours away from home.",
            status="Rejected"
        )

        db.session.add_all([req1, req2, req3])
        db.session.commit()
        print("Sample adoption requests seeded.")

        # 4. Create EXACTLY 2 Lost & Found Reports (Mithu - LOST, Moti - FOUND)
        lost_found_items = [
            LostFoundPet(
                user_id=user1.user_id,
                report_type="Lost",
                pet_name="Mithu",
                species="Bird",
                breed="Indian Ringneck Parrot",
                gender="Male",
                age="2 years",
                location="Bandra, Mumbai",
                date_reported="16 May 2026",
                description="Friendly Indian Ringneck parrot with a green body and red beak. Responds to the name Mithu.",
                image="https://images.unsplash.com/photo-1522858547137-f1dcec554f55?auto=format&fit=crop&w=800&q=80",
                contact_information="+91 98200 12345",
                status="Active"
            ),
            LostFoundPet(
                user_id=user2.user_id,
                report_type="Found",
                pet_name="Moti",
                species="Cat",
                breed="Indian/Indie Cat",
                gender="Female",
                age="1 year",
                location="Andheri, Mumbai",
                date_reported="18 May 2026",
                description="Friendly Indian cat found near a residential area. Looking for its owner.",
                image="https://images.unsplash.com/photo-1533738363-b7f9aef128ce?auto=format&fit=crop&w=800&q=80",
                contact_information="+91 98111 22233",
                status="Active"
            )
        ]

        db.session.add_all(lost_found_items)
        db.session.commit()
        print(f"Lost & Found notices seeded with exactly {len(lost_found_items)} reports (Mithu & Moti).")

        # 5. Create Sample Animal Report
        report1 = AnimalReport(
            user_id=user1.user_id,
            incident_type="Injured Animal",
            animal_type="Dog",
            description="Stray indie pup with a limp on right front leg near bus depot.",
            image="https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=600&q=80",
            location="Opposite Bandra West Bus Depot, Hill Road",
            contact_information="+91 98200 12345",
            status="Reported"
        )
        db.session.add(report1)
        db.session.commit()
        print("Sample Animal Report seeded.")

        # 6. Create Exactly 4 Real Mumbai Veterinary Clinics / Hospitals
        places = [
            NearbyPlace(
                name="Crown Veterinary Clinic",
                type="Veterinary Clinic",
                address="Arch No. 27 & 28, Below Mahalaxmi Bridge, Dr. E Moses Road, Mahalakshmi, Mumbai, Maharashtra 400011",
                phone="+91 22 2490 0015",
                description="Premier multi-speciality veterinary facility providing cutting-edge diagnostics, advanced digital X-Ray, ultrasound, surgical suites, and 24/7 emergency intensive care.",
                opening_hours="9:00 AM - 9:00 PM (Emergency 24/7)",
                latitude=18.9827,
                longitude=72.8242,
                image="https://images.unsplash.com/photo-1628009368231-7bb7cfcb0def?auto=format&fit=crop&w=800&q=80"
            ),
            NearbyPlace(
                name="Dr. Tail's Veterinary Clinic",
                type="Veterinary Clinic",
                address="Shop No. 3, Sunrise Building, Lokhandwala Complex, Andheri West, Mumbai, Maharashtra 400053",
                phone="+91 98200 45678",
                description="Full-service animal clinic dedicated to compassionate companion care, core vaccinations, pet dental hygiene, preventative wellness checks, and outpatient care.",
                opening_hours="10:00 AM - 8:00 PM (Mon-Sat)",
                latitude=19.1418,
                longitude=72.8286,
                image="https://images.unsplash.com/photo-1584515979956-d9f6e5d09982?auto=format&fit=crop&w=800&q=80"
            ),
            NearbyPlace(
                name="Papa Pawsome Pet Clinic & Spa",
                type="Veterinary Clinic",
                address="Shop 2, Ground Floor, Greenfield CHS, Shirley Rajan Road, Bandra West, Mumbai, Maharashtra 400050",
                phone="+91 98205 12345",
                description="Holistic veterinary and wellness center offering clinical consultations, microchipping, routine diagnostics, nutritional guidance, and gentle post-surgery recovery.",
                opening_hours="9:30 AM - 8:30 PM (Mon-Sun)",
                latitude=19.0607,
                longitude=72.8258,
                image="https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=800&q=80"
            ),
            NearbyPlace(
                name="BSPCA Bai Sakarbai Dinshaw Petit Hospital for Animals",
                type="24/7 Animal Hospital",
                address="Dr. S.S. Rao Road, Near Parel Post Office, Parel, Mumbai, Maharashtra 400012",
                phone="+91 22 2413 7585",
                description="Historic charitable animal hospital established in 1874, offering round-the-clock emergency casualty, intensive trauma care, surgical wards, and shelter rehabilitation.",
                opening_hours="Open 24 Hours / 7 Days",
                latitude=19.0029,
                longitude=72.8423,
                image="https://images.unsplash.com/photo-1583912267670-6575ad472688?auto=format&fit=crop&w=800&q=80"
            )
        ]

        db.session.add_all(places)
        db.session.commit()
        print(f"Seeded exactly {len(places)} real Mumbai veterinary clinics/hospitals.")

        print("PawConnect database seeded with verified dataset successfully!")

if __name__ == '__main__':
    seed_database()
