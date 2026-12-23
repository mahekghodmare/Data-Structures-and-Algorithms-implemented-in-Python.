
# Circular Queue Implementation in Python

class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    # ENQUEUE operation
    def enqueue(self, data):
        if (self.rear + 1) % self.size == self.front:
            print("Queue is Full")
            return

        if self.front == -1:
            self.front = 0

        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = data

        print(data, "inserted")

    # DEQUEUE operation
    def dequeue(self):
        if self.front == -1:
            print("Queue is Empty")
            return

        print(self.queue[self.front], "deleted")

        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.size

    # DISPLAY operation
    def display(self):
        if self.front == -1:
            print("Queue is Empty")
            return

        print("Circular Queue:")

        i = self.front

        while True:
            print(self.queue[i], end=" ")
            if i == self.rear:
                break
            i = (i + 1) % self.size

        print()


# Creating Circular Queue
cq = CircularQueue(5)

cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.enqueue(40)

cq.display()

cq.dequeue()
cq.dequeue()

cq.enqueue(50)
cq.enqueue(60)

cq.display()
