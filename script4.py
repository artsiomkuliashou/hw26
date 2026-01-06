#Script for sorting numbers in descending order
numbers = list(map(float, input("Enter an array of numbers separated by spaces: ").split()))
numbers.sort(reverse=True)
print (f"{numbers}")
