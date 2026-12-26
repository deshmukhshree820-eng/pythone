student = {
    "name": "Rahul",
    "age": 20,
    "city": "Pune"
}

print(student)

# Access value
print(student["name"])

# Add new value
student["marks"] = 85

# Update value
student["age"] = 21

# Remove value
student.pop("city")

print(student)