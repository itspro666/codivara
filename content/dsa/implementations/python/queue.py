from collections import deque
queue = deque()
for value in [12, 18, 25]:
    queue.append(value)
print(queue.popleft())
print(queue[0])
