'''
Membership operators are used to check whether a value is present inside a sequence or collection, such as a string, list, tuple or set.

Python has 2 membership operators:
1. in
2. not in

'''

numbers = [10, 20, 30, 40, 50]

print(20 in numbers)  #True
print(60 in numbers)  #False 

print(60 not in numbers)   #True
print(20 not in numbers)   #False
