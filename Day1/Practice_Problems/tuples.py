#Problem1:Count occurrences of an element
numbers = (10, 20, 30, 20, 40, 20, 50)
element = 20
count = numbers.count(element)
print("1. Occurrences of", element, ":", count)
#Problem2: Convert a tuple into a list and vice versa
my_tuple = (10, 20, 30, 40, 50)
my_list = list(my_tuple)
print("2. Tuple to List:", my_list)
new_tuple = tuple(my_list)
print("3. List to Tuple:", new_tuple)
