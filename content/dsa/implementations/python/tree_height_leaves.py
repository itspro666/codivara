class Node:
    def __init__(self, value, left=None, right=None): self.value, self.left, self.right = value, left, right
def height(node): return 0 if node is None else 1 + max(height(node.left), height(node.right))
def leaves(node): return 0 if node is None else (1 if node.left is None and node.right is None else leaves(node.left) + leaves(node.right))
root = Node(1, Node(2, Node(4), Node(5)), Node(3))
print(height(root), leaves(root))
