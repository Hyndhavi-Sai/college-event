import unittest
from event import register


class Test(unittest.TestCase):
    def test_success(self):
        self.assertEqual(register(50, 30), "Success")

    def test_full(self):
        self.assertEqual(register(50, 50), "Event Full")


if __name__ == "__main__":
    unittest.main()