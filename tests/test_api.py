import unittest
from app import create_app
from app.models.models import db, User, Substance
import json

class APITestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = self.app.test_client()

        with self.app.app_context():
            db.create_all()
            # Create a professional user
            user = User(username='pro', role='professional')
            user.set_password('pass')
            db.session.add(user)

            # Create a student user
            student = User(username='student', role='student')
            student.set_password('pass')
            db.session.add(student)

            # Add dummy substances
            s1 = Substance(name='DrugA', category='painkiller', half_life=4.0, toxicity_level=5, primary_organ='liver')
            s2 = Substance(name='DrugB', category='painkiller', half_life=2.0, toxicity_level=3, primary_organ='liver')
            db.session.add_all([s1, s2])
            db.session.commit()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    def login(self, username, password):
        return self.client.post('/login', data=dict(
            username=username,
            password=password
        ), follow_redirects=True)

    def test_get_substances(self):
        response = self.client.get('/substances')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(len(data) >= 2)

    def test_analyze_restricted(self):
        response = self.client.post('/analyze', json={'substance_ids': [1, 2]})
        self.assertEqual(response.status_code, 302) # Redirect to login

    def test_analyze_allowed(self):
        self.login('student', 'pass')
        response = self.client.post('/analyze', json={'substance_ids': [1, 2]})
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('overall_risk', data)

    def test_simulate_professional(self):
        self.login('pro', 'pass')
        response = self.client.post('/simulate', json={'scenarios': [{'substance_id': 1, 'dose': 100}]})
        self.assertEqual(response.status_code, 200)

    def test_diagnose_restricted_for_student(self):
        self.login('student', 'pass')
        response = self.client.post('/diagnose', json={'symptom_ids': [1]})
        self.assertEqual(response.status_code, 403)

if __name__ == '__main__':
    unittest.main()
