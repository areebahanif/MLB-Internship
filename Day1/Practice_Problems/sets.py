#Problem1: Find unique values from a list
numbers = [10, 20, 30, 20, 40, 10, 50, 30]
unique_values = set(numbers)
print("1. Unique Values:", unique_values)
#Problem 2: Perform union and intersection operations
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}
union_result = set1.union(set2)
intersection_result = set1.intersection(set2)
print("2. Union:", union_result)
print("3. Intersection:", intersection_result)
