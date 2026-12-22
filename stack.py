# Stack Implementation in Python
stack = []
# PUSH operation (Insert elements)
stack.append("A")
stack.append("B")
stack.append("C")
print("Stack after PUSH:", stack)
# PEEK operation (View top element)
print("Top element:", stack[-1])
# POP operation (Delete top element)
stack.pop()
print("Stack after POP:", stack)
# Display Stack
print("Stack elements:")
for element in reversed(stack):
    print(element)
