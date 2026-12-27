import unittest
from modules.binary_search_tree import BinarySearchTree

class TestBST(unittest.TestCase):
    def test_insert_traversal_search_delete(self):
        tree = BinarySearchTree()
        for value in (50, 30, 70, 20, 40, 60, 80):
            tree.insert(value)
        self.assertEqual(tree.inorder(), [20, 30, 40, 50, 60, 70, 80])
        self.assertTrue(tree.search(60))
        self.assertFalse(tree.search(99))
        self.assertTrue(tree.delete(50))
        self.assertEqual(tree.inorder(), [20, 30, 40, 60, 70, 80])

if __name__ == "__main__":
    unittest.main()
