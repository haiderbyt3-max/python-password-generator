import unittest
from src.password_generator import generate_password


class TestPasswordGenerator(unittest.TestCase):

    def test_password_length(self):
        password = generate_password(16)
        self.assertEqual(len(password), 16)

    def test_minimum_length(self):
        with self.assertRaises(ValueError):
            generate_password(5)

    def test_no_character_type(self):
        with self.assertRaises(ValueError):
            generate_password(
                16,
                False,
                False,
                False,
                False
            )


if __name__ == "__main__":
    unittest.main()