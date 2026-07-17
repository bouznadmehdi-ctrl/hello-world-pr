import unittest

from hello import greet


class TestGreet(unittest.TestCase):
    def test_greet_returns_greeting(self):
        self.assertEqual(greet("world"), "Hello, world!")

    def test_greet_uses_given_name(self):
        self.assertEqual(greet("Mehdi"), "Hello, Mehdi!")


if __name__ == "__main__":
    unittest.main()
