# Write a program to perform the follow operations
# 1. Create a tuple with differen datatypes
# 2. Create another tuple of integers
# 3. Create a new tuple by adding 9 to the previous tuple
# 4. Count the occurrence of an elements in the tuple
# 5. Perform slicing on tuple


# 1. Create a tuple with differen datatypes
mytuple = ("Joyce", 40, 50.5, True )
print(mytuple)


# 2. Create another tuple of integers
numbertuple = (1,2,3,4,5,6,7,8)
print(numbertuple)

# 3. add 9 to the previous tuple
numbertuple = numbertuple + (9,)
print(numbertuple)

# 4. Count the occurrence of an elements in the tuple
numtuple = (1,2,2,3,4,5,5,6,7,7,8,9,9)
print(numtuple.count(9))

# 5. Perform slicing on tuple
slice = numtuple[3:7]
print(slice)


