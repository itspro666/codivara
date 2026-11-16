class Node:
    def __init__(self, value):
        self.value, self.next = value, None

head = None
tail = None
for value in [10, 20, 30]:
    node = Node(value)
    if head is None:
        head = node
    else:
        tail.next = node
    tail = node
current = head
while current is not None:
    print(current.value, end=' ' if current.next else '\n')
    current = current.next
