
class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right

    def __str__(self):
        return f'TreeNode(data={self.data}, left={self.left}, right={self.right})'


class BinarySearchTree:
    def __init__(self, tree_data):
        self.root = None

        for value in tree_data:
            self.insert(value)

    def insert(self, value):
        new_node = TreeNode(value)

        if self.root is None:
            self.root = new_node
            return

        current = self.root

        while True:
            if value <= current.data:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right

    def data(self):
        return self.root

    def sorted_data(self):
        result = []

        def inorder(node):
            if node is None:
                return

            inorder(node.left)
            result.append(node.data)
            inorder(node.right)

        inorder(self.root)

        return result
