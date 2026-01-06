#displaying common elements in 2 lists on the screen
list1 = input("Enter list 1 fo compare: ").split()
list2 = input("Enter list 2 fo compare: ").split()
common = set(list1) & set(list2)
print (f"{list(common)}")
