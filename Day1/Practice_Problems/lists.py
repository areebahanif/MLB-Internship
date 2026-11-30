#Problem1:Find the largest number in a list
numbers = [45, 12, 89, 34, 67, 23]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num

print("1. Largest Number:", largest)
#Problem2:Find the second largest number
unique_numbers = list(set(numbers))
unique_numbers.sort()
second_largest = unique_numbers[-2]
print("2. Second Largest Number:", second_largest)
#Problem3:Remove duplicate values from a list
duplicate_list = [10, 20, 10, 30, 20, 40, 50, 30]
unique_list = []
for num in duplicate_list:
    if num not in unique_list:
        unique_list.append(num)
print("3. List Without Duplicates:", unique_list)
#Problem4:Reverse a list without using reverse()
original_list = [10, 20, 30, 40, 50]
reversed_list = []
for num in original_list:
    reversed_list.insert(0, num)
print("4. Reversed List:", reversed_list)
#Problem5:Find common elements between two lists
list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]
common_elements = []
for num in list1:
    if num in list2 and num not in common_elements:
        common_elements.append(num)
print("5. Common Elements:", common_elements)
