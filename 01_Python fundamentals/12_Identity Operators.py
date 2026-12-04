"""Identity operators are used to check whether two variables refer to the same object in memory.

Python has two identity operators:
1. is
2. is not

"""

a = [10, 20, 30]
b = a
print(a is b)   #True bcz b stors a list 

a = [10, 20, 30]
b = [10, 20, 30]
print(a is not b)  #True bcz both list elements same but list varies

#Using is with None
name = None
print(name is None)  #O/P:True

name = "Jeevitha"
print(name is None)   #O/P: False
