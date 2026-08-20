import os
import json
import unittest
from app import app, db
from models import User, Shelter, Pet, AdoptionRequest, RescueReport, LostFoundPet, Donation

class PawConnectTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        self.client = app.test_client()
        self.app_context = app.app_context()
        self.app_context.push()

    def tearDown(self):
        self.app_context.pop()

    def test_01_homepage(self):
        res = self.client.get('/')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'PawConnect', res.data)
        self.assertIn(b'Connecting Animals in Need with People Who Care', res.data)
        self.assertIn(b'Adopt a Pet', res.data)
        self.assertIn(b'Report Injured Animal', res.data)
        self.assertIn(b'Ask PawBuddy AI', res.data)
        self.assertIn(b'hero-pets.jpg', res.data)
        self.assertIn(b'pawconnect-logo.svg', res.data)
        # Ensure college name is completely removed
        self.assertNotIn(b'Amity University', res.data)

    def test_02_about_page(self):
        res = self.client.get('/about')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Mission &amp; Core Objectives' or b'Mission & Core Objectives', res.data)
        self.assertIn(b'Expected Impact', res.data)

    def test_03_browse_and_filter_pets(self):
        res = self.client.get('/pets/browse')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Bruno', res.data)
        self.assertIn(b'Mimi', res.data)

        res_dog = self.client.get('/pets/browse?species=Dog')
        self.assertEqual(res_dog.status_code, 200)
        self.assertIn(b'Bruno', res_dog.data)

        res_cat = self.client.get('/pets/browse?species=Cat')
        self.assertEqual(res_cat.status_code, 200)
        self.assertIn(b'Mimi', res_cat.data)

    def test_04_pet_detail_page(self):
        pet = Pet.query.first()
        self.assertIsNotNone(pet)
        res = self.client.get(f'/pets/{pet.id}')
        self.assertEqual(res.status_code, 200)
        self.assertIn(pet.name.encode(), res.data)
        self.assertIn(b'Health & Medical Information', res.data)

    def test_05_pawbuddy_ai_chat_api(self):
        res = self.client.post(
            '/api/pawbuddy/chat',
            json={'message': 'I found a bleeding injured dog what should I do?'}
        )
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data.get('type'), 'triage')

        res2 = self.client.post(
            '/api/pawbuddy/chat',
            json={'message': 'How does adoption work on PawConnect?'}
        )
        self.assertEqual(res2.status_code, 200)
        data2 = res2.get_json()
        self.assertEqual(data2.get('type'), 'adoption_guidance')

        res3 = self.client.post(
            '/api/pawbuddy/recommend',
            json={
                'preferred_species': 'Dog',
                'home_type': 'apartment',
                'activity_level': 'moderate',
                'time_alone_hours': 4,
                'has_kids': True,
                'other_pets': False
            }
        )
        self.assertEqual(res3.status_code, 200)
        rec_data = res3.get_json()
        self.assertTrue(len(rec_data.get('results', [])) > 0)
        self.assertIn('compatibility_score', rec_data['results'][0])

    def test_06_adoption_application_flow(self):
        pet = Pet.query.first()
        res = self.client.post(
            f'/adoption/apply/{pet.id}',
            data={
                'full_name': 'Test Adopter',
                'email': 'tester@example.com',
                'phone': '+91 99887 76655',
                'address': 'Marine Drive, Nariman Point',
                'city': 'Mumbai',
                'housing_type': 'Apartment',
                'has_yard': '1',
                'other_pets': 'None',
                'pet_experience_years': '4',
                'daily_hours_alone': '2',
                'reason': 'We love animals and would love to adopt this pet!'
            },
            follow_redirects=True
        )
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Application Tracker', res.data)
        self.assertIn(b'Test Adopter', res.data)

    def test_07_emergency_rescue_report_flow(self):
        res = self.client.post(
            '/rescue/report',
            data={
                'reporter_name': 'Citizen Good Samaritan',
                'reporter_phone': '+91 91234 56789',
                'reporter_email': 'citizen@example.com',
                'report_type': 'Injured Animal',
                'urgency': 'critical',
                'animal_type': 'Cat',
                'description': 'Found a kitten with an injured paw near Dadar station.',
                'location_address': 'Dadar West, near station exit 2',
                'landmark': 'Flower Market',
                'latitude': '19.0178',
                'longitude': '72.8478',
                'image_url': 'https://images.unsplash.com/photo-1548767797-d8c844163c4c?auto=format&fit=crop&w=600&q=80'
            },
            follow_redirects=True
        )
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Live Rescue Status Tracker', res.data)
        self.assertIn(b'Dadar West', res.data)

    def test_08_shelter_finder_and_lost_found(self):
        res_map = self.client.get('/shelters/map')
        self.assertEqual(res_map.status_code, 200)
        self.assertIn(b'Nearby Verified Animal Shelters', res_map.data)

        res_lf = self.client.get('/lost-found')
        self.assertEqual(res_lf.status_code, 200)
        self.assertIn(b'Lost &amp; Found Pets' or b'Lost & Found', res_lf.data)

    def test_09_donation_simulator(self):
        res = self.client.post(
            '/donate/process',
            data={
                'donor_name': 'Kind Donor',
                'donor_email': 'donor@kindness.org',
                'amount': '1500',
                'purpose': 'Emergency Rescue & Surgeries'
            },
            follow_redirects=True
        )
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Thank you, Kind Donor', res.data)

if __name__ == '__main__':
    unittest.main()
