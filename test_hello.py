import unittest
from hello import get_greeting

class TestHello(unittest.TestCase):
    def test_get_greeting(self):
        expected = "Hello, User! Welcome to Antigravity."
        self.assertEqual(get_greeting(), expected)

if __name__ == '__main__':
    unittest.main()
