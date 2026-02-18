# Integer
user_age = 17
# float
price = 20.5
# String
user_name = "Banana2025"
# Boolean
is_active = True # True or False
# Empty 
empty = None

# List can be update
fruits = ["apple", "banana"] 
# Tuple is immutable (cannot be update)
coordinates = (10, 20) 

print("Hello, Kalibutan")
print(user_name, user_age, price, is_active) 
print("Name:", user_name) 
print("Age:", user_age) 
print("Price:", price) 
print("Active:", is_active)

# Difference between List & Tuple
print("My favorite Fruit is", fruits[0])
print("My favorite Number is ", coordinates[0])

# Update List
fruits[0] = "Orange"
print("My favorite Fruit is", fruits[0])
# this is not allowed, cannot update content
# coordinates[0] = 11