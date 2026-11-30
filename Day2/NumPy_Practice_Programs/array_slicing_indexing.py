
import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60])

print("Original Array:")
print(arr)

# Indexing
print("First Element:", arr[0])
print("Third Element:", arr[2])
print("Last Element:", arr[-1])

# Slicing
print("First Three Elements:", arr[0:3])
print("Elements from Index 2 to 4:", arr[2:5])
print("Elements from Index 3 onwards:", arr[3:])
