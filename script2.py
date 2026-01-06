
import string
string_input = input("Enter string: ")

upper_case = sum(1 for c in string_input if c.isupper())
lower_case = sum(1 for c in string_input if c.islower())
digits = sum(1 for c in string_input if c.isdigit())
punctuation_marks = sum(1 for char in string_input if char in string.punctuation)

print (f"len upper case - {upper_case}")
print (f"len lower case - {lower_case}")
print (f"len digits - {digits}")
print (f"len punctuation marks - {punctuation_marks}")
