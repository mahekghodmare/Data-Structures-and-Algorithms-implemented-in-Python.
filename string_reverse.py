# Program to Reverse a String

def reverse_string(s):
    return s[::-1]


string = input("Enter a string: ")

result = reverse_string(string)

print("Original String:", string)
print("Reversed String:", result)