import unittest

from app.utils.password_helper import PasswordHelper


class TestPasswordHelper(unittest.TestCase):
    def test_hash_password_returns_different_value(self) -> None:
        password = "Admin@123"

        password_hash = PasswordHelper.hash_password(password)

        self.assertNotEqual(password, password_hash)
        self.assertIsInstance(password_hash, str)

    def test_verify_password_returns_true_for_correct_password(
        self,
    ) -> None:
        password = "Admin@123"
        password_hash = PasswordHelper.hash_password(password)

        result = PasswordHelper.verify_password(
            password,
            password_hash,
        )

        self.assertTrue(result)

    def test_verify_password_returns_false_for_wrong_password(
        self,
    ) -> None:
        password_hash = PasswordHelper.hash_password(
            "Admin@123"
        )

        result = PasswordHelper.verify_password(
            "WrongPassword",
            password_hash,
        )

        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()