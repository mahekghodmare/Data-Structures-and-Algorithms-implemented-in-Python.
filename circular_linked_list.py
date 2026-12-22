
# Program to Implement Circular Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return

        temp = self.head

        while temp.next != self.head:
            temp = temp.next

        temp.next = new_node
        new_node.next = self.head

    def delete(self, key):
        if self.head is None:
            print("List is empty.")
            return

        current = self.head
        previous = None

        while True:
            if current.data == key:
                break

            previous = current
            current = current.next

            if current == self.head:
                print("Element not found.")
                return

        if current == self.head:
            if current.next == self.head:
                self.head = None
            else:
                last = self.head

                while last.next != self.head:
                    last = last.next

                self.head = self.head.next
                last.next = self.head
        else:
            previous.next = current.next

    def display(self):
        if self.head is None:
            print("List is empty.")
            return

        temp = self.head

        while True:
            print(temp.data, end=" -> ")
            temp = temp.next

            if temp == self.head:
                break

        print("(Back to Head)")


# Main Program
cll = CircularLinkedList()

cll.insert(10)
cll.insert(20)
cll.insert(30)

print("Circular Linked List:")
cll.display()

cll.delete(20)

print("After Deletion:")
cll.display()
