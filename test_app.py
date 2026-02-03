import unittest
from app import greet

class TestApp(unittest.TestCase):
    def test_greet(self):
        name = "Tester"
        expected = "Hello, Tester! Welcome to Antigravity."
        self.assertEqual(greet(name), expected)

if __name__ == '__main__':
    unittest.main()
