import unittest
from app import create_app
from models import db, User, Pet, AdoptionRequest, LostFoundPet, AnimalReport, NearbyPlace
from services.pet_service import PetService

class PawConnectTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Strictly isolated in-memory database for testing
        cls.app = create_app(config_override={
            'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
            'TESTING': True,
            'WTF_CSRF_ENABLED': False
        })

    def setUp(self):
        self.client = self.app.test_client()
        with self.app.app_context():
            db.create_all()

            # Seed test pets
            p1 = Pet(name="Bruno", species="Dog", breed="Labrador Retriever", gender="Male", size="Large", age_years=2, image="https://images.unsplash.com/photo-1587300003388-59208cc962cb?auto=format&fit=crop&w=800&q=80", description="Friendly Labrador", availability="Available")
            p2 = Pet(name="Oliver", species="Cat", breed="Siamese Cat", gender="Male", size="Small", age_years=2, image="https://images.unsplash.com/photo-1568152950566-c1bf43f4ab28?auto=format&fit=crop&w=800&q=80", description="Siamese cat", availability="Available")
            p3 = Pet(name="Sunny", species="Bird", breed="Cockatiel", gender="Male", size="Small", age_years=2, image="https://images.unsplash.com/photo-1520808663317-647b476a81b9?auto=format&fit=crop&w=800&q=80", description="Cockatiel bird", availability="Available")
            p4 = Pet(name="Shelly", species="Turtle", breed="Red-eared Slider Turtle", gender="Female", size="Small", age_years=3, image="https://images.unsplash.com/photo-1437622368342-7a3d73a34c8f?auto=format&fit=crop&w=800&q=80", description="Aquatic turtle", availability="Available")
            p5 = Pet(name="Rocky", species="Dog", breed="Beagle", gender="Male", size="Medium", age_years=3, image="https://images.unsplash.com/photo-1537151608828-ea2b11777ee8?auto=format&fit=crop&w=800&q=80", description="Beagle dog", availability="Available")
            db.session.add_all([p1, p2, p3, p4, p5])

            # Seed user
            user1 = User(name="Aditi Sharma", email="user@pawconnect.org", phone="+91 98200 12345", address="Bandra West, Mumbai")
            user1.set_password("user123")
            db.session.add(user1)

            # Seed sample adoption request
            req1 = AdoptionRequest(user_id=1, pet_id=1, applicant_name="Aditi Sharma", email="user@pawconnect.org", phone="+91 98200 12345", address="Bandra West, Mumbai", housing_type="Apartment", pet_experience="1-3 years", family_members=3, children=False, other_pets="None", reason="We love Labradors", status="Approved")
            db.session.add(req1)

            # Seed 4 real clinics
            c1 = NearbyPlace(name="Crown Veterinary Clinic", type="Veterinary Clinic", address="Mahalaxmi, Mumbai", phone="+91 22 2490 0015", description="Premier veterinary facility")
            c2 = NearbyPlace(name="Dr. Tail's Veterinary Clinic", type="Veterinary Clinic", address="Andheri West, Mumbai", phone="+91 98200 45678", description="Small animal clinic")
            c3 = NearbyPlace(name="Papa Pawsome Pet Clinic & Spa", type="Veterinary Clinic", address="Bandra West, Mumbai", phone="+91 98205 12345", description="Pet clinic")
            c4 = NearbyPlace(name="BSPCA Hospital", type="24/7 Animal Hospital", address="Parel, Mumbai", phone="+91 22 2413 7585", description="Historic 24/7 hospital")
            db.session.add_all([c1, c2, c3, c4])

            # Seed EXACTLY 2 Lost & Found pets (Mithu - LOST, Moti - FOUND)
            l1 = LostFoundPet(report_type="Lost", pet_name="Mithu", species="Bird", breed="Indian Ringneck Parrot", gender="Male", location="Bandra, Mumbai", date_reported="16 May 2026", description="Friendly Indian Ringneck parrot with green body and red beak.", image="https://images.unsplash.com/photo-1522858547137-f1dcec554f55?auto=format&fit=crop&w=800&q=80", contact_information="+91 98200 12345")
            f1 = LostFoundPet(report_type="Found", pet_name="Moti", species="Cat", breed="Indian/Indie Cat", gender="Female", location="Andheri, Mumbai", date_reported="18 May 2026", description="Friendly Indian cat found near residential area.", image="https://images.unsplash.com/photo-1533738363-b7f9aef128ce?auto=format&fit=crop&w=800&q=80", contact_information="+91 98111 22233")
            db.session.add_all([l1, f1])

            db.session.commit()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    def test_home_page_shows_3_featured_pets_and_valid_stats(self):
        res = self.client.get('/')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Bruno', res.data)
        self.assertIn(b'Oliver', res.data)
        self.assertIn(b'Sunny', res.data)
        with self.app.app_context():
            featured = PetService.get_featured_pets(3)
            self.assertEqual(len(featured), 3)
            names = [p.name for p in featured]
            self.assertEqual(names, ["Bruno", "Oliver", "Sunny"])

    def test_adopt_page_loads_all_pets_initially(self):
        res = self.client.get('/adopt')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Bruno', res.data)
        self.assertIn(b'Oliver', res.data)
        self.assertIn(b'Sunny', res.data)
        self.assertIn(b'Shelly', res.data)
        self.assertIn(b'Rocky', res.data)
        self.assertNotIn(b'No pets matched your filter', res.data)

    def test_adopt_filtering_by_species_and_search(self):
        # Filter Dog
        res_dog = self.client.get('/adopt?species=Dog')
        self.assertEqual(res_dog.status_code, 200)
        self.assertIn(b'Bruno', res_dog.data)
        self.assertIn(b'Rocky', res_dog.data)
        self.assertNotIn(b'Oliver', res_dog.data)

        # Search query
        res_q = self.client.get('/adopt?q=Beagle')
        self.assertEqual(res_q.status_code, 200)
        self.assertIn(b'Rocky', res_q.data)
        self.assertNotIn(b'Bruno', res_q.data)

    def test_lost_found_shows_only_mithu_and_moti(self):
        res = self.client.get('/lost-found')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Mithu', res.data)
        self.assertIn(b'LOST PET', res.data)
        self.assertIn(b'Moti', res.data)
        self.assertIn(b'FOUND PET', res.data)
        with self.app.app_context():
            lost_items = LostFoundPet.query.all()
            self.assertEqual(len(lost_items), 2)
            lost_names = [item.pet_name for item in lost_items]
            self.assertEqual(lost_names, ['Mithu', 'Moti'])

    def test_nearby_shows_exactly_4_real_places(self):
        res = self.client.get('/nearby')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Crown Veterinary Clinic', res.data)
        self.assertIn(b'Dr. Tail', res.data)
        self.assertIn(b'Papa Pawsome Pet Clinic', res.data)
        self.assertIn(b'BSPCA Hospital', res.data)
        with self.app.app_context():
            self.assertEqual(NearbyPlace.query.count(), 4)

    def test_auth_login_and_my_requests(self):
        # Login test
        res_login = self.client.post('/login', data={'email': 'user@pawconnect.org', 'password': 'user123'}, follow_redirects=True)
        self.assertEqual(res_login.status_code, 200)

        # Access My Requests
        res_req = self.client.get('/requests')
        self.assertEqual(res_req.status_code, 200)
        self.assertIn(b'My Adoption Requests', res_req.data)
        self.assertIn(b'Bruno', res_req.data)

        # Access Profile
        res_prof = self.client.get('/profile')
        self.assertEqual(res_prof.status_code, 200)
        self.assertIn(b'Aditi Sharma', res_prof.data)

if __name__ == '__main__':
    unittest.main()
