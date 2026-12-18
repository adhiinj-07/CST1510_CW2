import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from auth import register_user
from auth import generate_hash, is_valid_hash


class TestAuthentication(unittest.TestCase):
    def test_empty_username(self):
        with TemporaryDirectory() as folder:
            users_file = Path(folder) / "users.txt"

            success, message = register_user(
                "", "TestPassword123!", path=users_file
            )

            self.assertFalse(success)
            self.assertEqual(
                message,
                "Username cannot be empty or contain a comma."
            )
            self.assertFalse(users_file.exists())

    def test_correct_password(self):
        password = "TestPassword123!"

        hashed = generate_hash(password)

        self.assertTrue(is_valid_hash(password, hashed))

    def test_password_salt(self):
        password = "TestPassword123!"

        hash1 = generate_hash(password)
        hash2 = generate_hash(password)
    def test_short_password(self):
        with TemporaryDirectory() as folder:
            users_file = Path(folder) / "users.txt"

            success, message = register_user(
                "testuser", "123", path=users_file
            )

            self.assertFalse(success)
            self.assertEqual(
                message,
                "Password must be at least 8 characters."
            )
    def test_duplicate_username(self):
        with TemporaryDirectory() as folder:
            users_file = Path(folder) / "users.txt"

            register_user(
                "testuser",
                "Password123!",
                path=users_file
            )

            success, message = register_user(
                "testuser",
                "Password456!",
                path=users_file
            )

            self.assertFalse(success)
            self.assertEqual(
                message,
                "That username is already taken."
            )  
if __name__ == "__main__":
    unittest.main()