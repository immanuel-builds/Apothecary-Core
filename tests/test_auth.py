import unittest
from app import create_app
from app.models.models import db, User

class AuthTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = self.app.test_client()
        with self.app.app_context():
            db.create_all()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    def test_register_and_login(self):
        # Register
        response = self.client.post('/register', data=dict(
            username='newuser',
            password='password',
            role='student'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)

        # Login
        response = self.client.post('/login', data=dict(
            username='newuser',
            password='password'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Dashboard', response.data)

if __name__ == '__main__':
    unittest.main()
