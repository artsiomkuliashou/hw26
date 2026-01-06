#displaying common and uniquie elements in 2 lists on the screen
list1 = input("Enter list 1: ").split()
list2 = input("Enter list 2: ").split()
common = set(list1) & set(list2)
not_common = set(list1) ^ set(list2)
print (f"common elements in lists - {list(common)}")
print (f"uniquie elements in lists - {list(not_common)}")
