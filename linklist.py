
class Node:
    def __init__(self, data=None, next_node=None):
        self.data = data
        self.next_node = next_node
# Creating nodes
node1 = Node("A")
node2 = Node("B")
node3 = Node("C")
# Connecting nodes
node1.next_node = node2
node2.next_node = node3
# Linked List Traversal
current_node = node1
print("Linked List Traversal:")
while current_node is not None:
    print(current_node.data, end=" -> ")
    current_node = current_node.next_node
print("None")
