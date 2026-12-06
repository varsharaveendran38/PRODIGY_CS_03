import unittest
from password_checker import check_password


class TestPasswordChecker(unittest.TestCase):
    def test_very_weak(self):
        self.assertEqual(check_password("abc")["strength"], "Very Weak")

    def test_common_password(self):
        self.assertIn(check_password("password")["strength"], ("Very Weak", "Weak"))

    def test_moderate(self):
        self.assertIn(check_password("Hello1234x")["strength"], ("Moderate", "Weak"))

    def test_strong(self):
        self.assertIn(check_password("Tr1cky!Pass#99")["strength"], ("Strong", "Very Strong"))

    def test_very_strong(self):
        self.assertEqual(check_password("v7#Kp!9zLq@2Wm$X")["strength"], "Very Strong")

    def test_feedback_for_missing_types(self):
        fb = " ".join(check_password("alllowercase")["feedback"])
        self.assertIn("uppercase", fb)
        self.assertIn("numbers", fb)
        self.assertIn("special", fb)

    def test_repeats_and_sequences(self):
        fb = " ".join(check_password("Aaaa1234!xyz")["feedback"])
        self.assertIn("repeating", fb)
        self.assertIn("sequences", fb)


if __name__ == "__main__":
    unittest.main()