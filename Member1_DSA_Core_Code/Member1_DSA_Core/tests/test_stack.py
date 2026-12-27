import unittest
from modules.stack import Stack

class TestStack(unittest.TestCase):
    def test_push_pop(self):
        s = Stack()
        self.assertTrue(s.push(10))
        self.assertTrue(s.push(20))
        self.assertEqual(s.pop(), 20)
        self.assertEqual(s.pop(), 10)
        self.assertIsNone(s.pop())

    def test_capacity(self):
        s = Stack(1)
        self.assertTrue(s.push(5))
        self.assertFalse(s.push(6))

if __name__ == "__main__":
    unittest.main()
