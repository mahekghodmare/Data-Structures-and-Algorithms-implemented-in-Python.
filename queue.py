# Queue Implementation in Python
from collections import deque
queue = deque()
# ENQUEUE operation (Insert elements)
queue.append("A")
queue.append("B")
queue.append("C")
print("Queue after ENQUEUE:", list(queue))
# FRONT operation
print("Front element:", queue[0])
# DEQUEUE operation (Delete front element)
queue.popleft()
print("Queue after DEQUEUE:", list(queue))
# Display Queue
print("Queue elements:")

for element in queue:
    print(element)
