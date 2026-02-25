import unittest

from password_policy import is_password_valid


class PasswordPolicyTests(unittest.TestCase):
    def test_password_without_digit_is_rejected(self):
        self.assertFalse(is_password_valid("motdepasse"))

    def test_password_with_digit_is_accepted(self):
        self.assertTrue(is_password_valid("motdepasse1"))


if __name__ == "__main__":
    unittest.main()
