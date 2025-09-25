#Accessing elements (index.ing)

import array
numbers = array.array('i',[1,2,3,4])
print(numbers)

#array in float
import array
floats= array.array('f',[1.1,2.2,3.3])
print(floats)

#Accessing elements (index.ing)
numbers = array.array('i',[10,20,30,40])
print(numbers[0])
print(numbers[2])

#slicing arrays
import array
numbers = array.array('i',[10,20,30,40,50])
print(numbers[1:4])
print(numbers[::-1])


#adding elements
import array
numbers = array.array('i',[1,2,3])
numbers.append(4)
print(numbers)

#insert at specific index
numbers.insert(1,10)
print(numbers)

#removing elements
numbers.remove(10)
print(numbers)

#remove elements by index
del numbers[0]
print(numbers)

#basic operations on array
print(len(numbers))
print(sum(numbers))
print(max(numbers))
print(min(numbers))
