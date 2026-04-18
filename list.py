# # #list in python
# # What is a List
# # List v Array
# # Create
# # Access
# # Edit
# # Add
# # Delete
# # Operations
# # Functions
# # What is a List
# # A list is a collection of items that are ordered and changeable.In Python, lists  are written with square brackets [] and can contain items
# # #  of different data types.
# # item = ['apple',12,3.91,12j,'aweden']
# # print(item)
# # # List v Array
# # #array is more faster because the data is stored in contiguous memory locations and all elements are of the same data type.
# # #  Lists, on the other hand, can contain elements of different data types and are stored as references to objects in memory,
# # #  which can lead to slower performance when accessing or modifying elements.
# # #list is immutable but array is mutable
# # # Create  
# multi dimensional list
#2D list
# fav_list = [['wajid','haseeb','hassan'],['ali','ahmed','usman',[1,2,3,4,5]]]
# print(fav_list)
#3D list    
# my_list = [1, 2, 3, 4, 5] 
# # print(my_list)
# # # Access        
# # print(my_list[0])  # Output: 1
# # print(my_list[0:5:1])
# print(my_list[:5:2])
# # Edit
# my_list[1] = 10
# print(my_list)
# # Add     
# my_list.append(6)
# print(my_list)
# my_list.insert(0, "the are favorite numbers")
# print(my_list)
# # Delete
# my_list.remove(10)
# print(my_list)
# del my_list[0]
# print(my_list)
# del my_list[0:5]
# print(my_list)
# # Operations
# list1 = [1, 2, 3]
# list2 = [4, 5, 6]
# # Concatenation
# # list3 = list1 + list2   
# # print(list3)
# list3 = list1 * 3  
# print(list3)
# for i in list1:
#     print(i)
# for i in range(len(fav_list)):
#     print(i)
# # Functions
# my_list = [1, 2, 3, 4, 5] 
#functions
# print(len(my_list))
# print(min(my_list))
# print(max(my_list)) 
# print(list(reversed(my_list)))
# print(my_list.sort())

#question
# wajidriaz78@gmail.com remove @ previous words and print only @gmail.com
# email = "wajidriaz78@gmail.com"
# domain = email.split('@')[1]
# print(domain)