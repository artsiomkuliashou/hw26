#checking a tuple for uniqueness of elements
my_tuple = tuple(input("Enter tuple elements split spaces: ").split())
print (f"{len(my_tuple) == len(set(my_tuple))}")
