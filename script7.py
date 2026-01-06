#common chars in 2 strings
string1 = input("Enter string1: ")
string2 = input("Enter string2: ")
char_list1 = list(string1)
char_list2 = list(string2)
common = set(char_list1) & set(char_list2)
print (f"{list(common)}")
