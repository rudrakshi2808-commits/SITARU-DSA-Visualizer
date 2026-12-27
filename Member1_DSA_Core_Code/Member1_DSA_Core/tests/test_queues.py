import unittest
from modules.queue import LinearQueue
from modules.circular_queue import CircularQueue

class TestQueues(unittest.TestCase):
    def test_linear_queue(self):
        q = LinearQueue(2)
        self.assertTrue(q.enqueue(1))
        self.assertTrue(q.enqueue(2))
        self.assertFalse(q.enqueue(3))
        self.assertEqual(q.dequeue(), 1)
        self.assertEqual(q.front(), 2)

    def test_circular_queue_wraparound(self):
        q = CircularQueue(3)
        for value in (1, 2, 3):
            self.assertTrue(q.enqueue(value))
        self.assertEqual(q.dequeue(), 1)
        self.assertTrue(q.enqueue(4))
        self.assertEqual(q.display(), [2, 3, 4])
        self.assertEqual(q.dequeue(), 2)

if __name__ == "__main__":
    unittest.main()
