#median of a list of numbers
numbers = list(map(float, input("Enter an array of numbers separated by spaces: ").split()))
if len(numbers) % 2 == 0:
    mid1 = numbers[len(numbers) // 2 - 1]
    mid2 = numbers[len(numbers) // 2]
    print (f"median = {(mid1+mid2)/2}")
else:
    mid = numbers[len(numbers) // 2]
    print (f"median = {mid}")
