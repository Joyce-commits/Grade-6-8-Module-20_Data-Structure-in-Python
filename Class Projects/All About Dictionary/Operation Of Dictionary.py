# Dictionary
my_dict = {
    'Name':'Zara',
    'Age' : 7,
    'Grade' : 'A'
}

print(my_dict)

# Accessing element in the dictionary
print(my_dict['Name'])

# updating value
my_dict['Age'] = 6
print(my_dict)

# add elements in dictionary
my_dict['Gender'] = 'Female'
print(my_dict)

# remove element in dictionary
my_dict.pop('Gender')
print(my_dict)

# accessing a particular element in the dictionary using get method
name = my_dict['Name']
print(name)

# clear all the elements in the dictionary
my_dict.clear()
print(my_dict)









