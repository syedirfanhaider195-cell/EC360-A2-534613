import unittest
from auth_service import register_user, users

class TestAuth(unittest.TestCase):

    # Clear users before every test
    def setUp(self):
        users.clear()

    # Test successful registration
    def test_registration(self):
        result = register_user("test@example.com", "Password123!")
        self.assertEqual(result, "Registration successful")

    # Test duplicate registration
    def test_duplicate_user(self):
        register_user("test@example.com", "Password123!")
        result = register_user("test@example.com", "Password123!")
        self.assertEqual(result, "User already exists")

    # Test short password
    def test_short_password(self):
        result = register_user("test@example.com", "123")
        self.assertEqual(result, "Password is too short")

    # Test password hashing
    def test_password_hashing(self):
        register_user("test@example.com", "Password123!")
        self.assertNotEqual(
            users["test@example.com"]["password"],
            "Password123!"
        )

if __name__ == "__main__":
    unittest.main()