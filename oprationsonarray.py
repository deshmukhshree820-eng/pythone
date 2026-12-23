import numpy as np

# 1. Create NumPy Arrays
arr1 = np.array([10, 20, 30, 40, 50])
arr2 = np.array([5, 10, 15, 20, 25])

print("Array 1:", arr1)
print("Array 2:", arr2)

# 2. Addition
print("Addition:", arr1 + arr2)

# 3. Subtraction
print("Subtraction:", arr1 - arr2)

# 4. Multiplication
print("Multiplication:", arr1 * arr2)

# 5. Division
print("Division:", arr1 / arr2)

# 6. Square
print("Square of Array 1:", np.square(arr1))

# 7. Square Root
print("Square Root:", np.sqrt(arr1))

# 8. Power
print("Power:", np.power(arr1, 2))

# 9. Maximum Value
print("Maximum:", np.max(arr1))

# 10. Minimum Value
print("Minimum:", np.min(arr1))

# 11. Sum
print("Sum:", np.sum(arr1))

# 12. Mean
print("Mean:", np.mean(arr1))

# 13. Standard Deviation
print("Standard Deviation:", np.std(arr1))

# 14. Sorting
arr3 = np.array([50, 10, 40, 20, 30])
print("Sorted Array:", np.sort(arr3))
