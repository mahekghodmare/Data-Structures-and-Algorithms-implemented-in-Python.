# Program to Check Whether a String is a Palindrome

def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]


string = input("Enter a string: ")

if is_palindrome(string):
    print("The string is a Palindrome.")
else:
    print("The string is not a Palindrome.")