
# Creating a list
my_list = [10, 20, 30, 40, 50]

print("Original List:", my_list)

# 1. Append - Add element at the end
my_list.append(60)
print("After Append:", my_list)

# 2. Insert - Add element at a specific position
my_list.insert(2, 25)
print("After Insert:", my_list)

# 3. Remove - Remove an element
my_list.remove(30)
print("After Remove:", my_list)

# 4. Pop - Remove last element
my_list.pop()
print("After Pop:", my_list)

# 5. Sort - Arrange in ascending order
my_list.sort()
print("After Sort:", my_list)

# 6. Reverse - Reverse the list
my_list.reverse()
print("After Reverse:", my_list)

# 7. Length - Find number of elements
print("Length of List:", len(my_list))

# 8. Access an element
print("First Element:", my_list[0])

# 9. Slicing
print("List Slicing:", my_list[1:4])

# 10. Extend - Add multiple elements
my_list.extend([70, 80])
print("After Extend:", my_list)

# 11. Count - Count occurrences
numbers = [10, 20, 10, 30, 10]
print("Count of 10:", numbers.count(10))

# 12. Index - Find element position
print("Index of 20:", numbers.index(20))

# 13. Clear - Remove all elements
my_list.clear()
print("After Clear:", my_list)
