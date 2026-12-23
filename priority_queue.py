
# Priority Queue Implementation in Python

import heapq

priority_queue = []

# INSERT operation
heapq.heappush(priority_queue, (3, "A"))
heapq.heappush(priority_queue, (1, "B"))
heapq.heappush(priority_queue, (2, "C"))

print("Priority Queue:", priority_queue)

# DELETE operation
print("Deleted element:")

while priority_queue:
    priority, element = heapq.heappop(priority_queue)
    print(element, "with priority", priority)
