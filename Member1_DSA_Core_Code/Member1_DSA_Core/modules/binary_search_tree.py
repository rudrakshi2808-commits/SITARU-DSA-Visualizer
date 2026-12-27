class BSTNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:
    """Binary Search Tree. Duplicate values are ignored."""

    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = BSTNode(value)
            return True
        current = self.root
        while True:
            if value == current.data:
                return False
            if value < current.data:
                if current.left is None:
                    current.left = BSTNode(value)
                    return True
                current = current.left
            else:
                if current.right is None:
                    current.right = BSTNode(value)
                    return True
                current = current.right

    def search(self, value):
        current = self.root
        while current is not None:
            if value == current.data:
                return True
            current = current.left if value < current.data else current.right
        return False

    def _delete(self, node, value):
        if node is None:
            return None, False
        if value < node.data:
            node.left, deleted = self._delete(node.left, value)
            return node, deleted
        if value > node.data:
            node.right, deleted = self._delete(node.right, value)
            return node, deleted

        if node.left is None:
            return node.right, True
        if node.right is None:
            return node.left, True

        successor = node.right
        while successor.left is not None:
            successor = successor.left
        node.data = successor.data
        node.right, _ = self._delete(node.right, successor.data)
        return node, True

    def delete(self, value):
        self.root, deleted = self._delete(self.root, value)
        return deleted

    def inorder(self):
        result = []
        def visit(node):
            if node:
                visit(node.left)
                result.append(node.data)
                visit(node.right)
        visit(self.root)
        return result

    def preorder(self):
        result = []
        def visit(node):
            if node:
                result.append(node.data)
                visit(node.left)
                visit(node.right)
        visit(self.root)
        return result

    def postorder(self):
        result = []
        def visit(node):
            if node:
                visit(node.left)
                visit(node.right)
                result.append(node.data)
        visit(self.root)
        return result

    def clear(self):
        self.root = None
