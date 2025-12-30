# List 

students = [1, "Nabhya", 13, "A", "O+", "B", "Male"]

Fruits = ["Mango", "Banana", "Apple", "Grapes", "Orange"]   

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Operations on List

# print the list 
print(numbers)

# Print the length of the list
print("The length of the list : ",len(Fruits))

# Accessing elements in the list

print(Fruits[2])  

# Slicing the list
print(Fruits[1:4])

# Iterating through the list
for i in Fruits:
    print(i)
    
# Concatenation of lists
new_list = students + Fruits
print(new_list)

# Append an element to the list
Fruits.append("Kiwi")
print(Fruits)

# remove an element from the list
Fruits.remove("Banana")
print(Fruits)

# Reverse the list
Fruits.reverse()
print(Fruits)

# Sort the list
Fruits.sort()
print(Fruits)