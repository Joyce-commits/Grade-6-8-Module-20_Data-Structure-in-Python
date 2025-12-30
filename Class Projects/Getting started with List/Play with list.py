L = [4,5,1,2,9,7,10,8]
print("Original List : " , L)

# variable to store the sum of the list
count = 0

# Finding the sum
for i in L:
	count = count + 1

# divide the total elements by number of elements
average = count/len(L)

print("Sum = ", count)
print("Average = ", average)

# sorting the elements of the list
L.sort()

# Printing the first element
print("Smallest element is : " , L[0])

# print the last element
print("Last element : ", L[-1])

