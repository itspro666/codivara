class Node:
    def __init__(self, value): self.value, self.left, self.right = value, None, None
def insert(root, value):
    if root is None: return Node(value)
    if value < root.value: root.left = insert(root.left, value)
    elif value > root.value: root.right = insert(root.right, value)
    return root
def inorder(node):
    return inorder(node.left) + [node.value] + inorder(node.right) if node else []
root = None
for value in [5, 3, 7, 2, 4, 6, 8]: root = insert(root, value)
print(*inorder(root))
print("true" if root.right.left.value == 6 else "false")
