
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6])

print("Original Array:")
print(arr)

# Reshape into 2 rows and 3 columns
reshaped_2d = arr.reshape(2, 3)

print("Reshaped into 2D Array:")
print(reshaped_2d)

# Reshape into 3 rows and 2 columns
reshaped_3d = arr.reshape(3, 2)

print("Reshaped into 3x2 Array:")
print(reshaped_3d)
