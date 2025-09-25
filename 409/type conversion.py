# type conversion

#ist_tuple
my_list = [1,2,3,4,]
my_tuple = tuple(my_list)
print(my_tuple)
print(type(my_tuple))

#tuple_list
my_tuple = (5,6,7)
my_list = list(my_tuple)
print(my_list)
print(type( my_list))

#list_set
my_list = [1,2,2,3,3,4,]
my_set = set(my_list)
print(my_set)
print(type(my_set))

#set_list
my_set ={10,20,30}
my_list= list(my_set)
print(my_list)

#dictionary_list of keys
student = {'name':'shalini','age':17,'grade':'A'}
keys_list = list(student.keys())
print(keys_list)

#dictionary_list of values
student = {'name':'shalini','age':17,'grades':'A'}
values_list = list(student.values())
print(values_list)

#dictionary_list of items
student ={'name':'shalini','age': 17}
items_list = list(student.items())
print(items_list)

