# Write a Python program using NumPy to create an array containing [7, 14, 21, 28, 35, 42, 49, 56] and perform the following operations:
# Display the first four elements.
# Extract elements from index 3 to index 6.
# Subtract 7 from all elements using a vectorized operation. 

import numpy as np

arr = np.array([7, 14, 21, 28, 35, 42, 49, 56])

print("First four elements:", arr[:4])
print("Elements from index 3 to 6:", arr[3:7])
print("After subtracting 7:", arr - 7)


import numpy as np

arr = np.array([15, 25, 35, 45, 55, 65])

# Display elements at index 1 and 4
print("Elements at index 1 and 4:", arr[[1, 4]])
# Extract elements from index 2 to 5
print("Elements from index 2 to 5:", arr[2:6])
# Multiply each element by 3
print("After multiplying by 3:", arr * 3)