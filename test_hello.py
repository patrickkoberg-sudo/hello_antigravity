import unittest
from hello import get_greeting

class TestHello(unittest.TestCase):
    def test_get_greeting_default(self):
        expected = "Hello, User! Welcome to Antigravity."
        self.assertEqual(get_greeting(), expected)

    def test_get_greeting_custom(self):
        expected = "Hello, Alice! Welcome to Antigravity."
        self.assertEqual(get_greeting("Alice"), expected)

if __name__ == '__main__':
    unittest.main()
