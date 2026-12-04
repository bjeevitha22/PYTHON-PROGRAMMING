#Valid variable names
name = "Jeevitha"
student_age = 20
mark1 = 90
total_marks = 450

#Multiple variable
a, b, c = 10, 20, 30
print(a)
print(b)
print(c)

#Same value for multiple variable
a = b = c = 100
print(a)
print(b)
print(c)

#Updating variable names
age = 19
print(age)
age = 20
print(age)

#Swap variables
a = 10
b = 20
temp = a
a = b
b = temp
print("a =", a)
print("b =", b)

#Without temp variable
a = 10
b = 20
a, b = b, a
print("a =", a)
print("b =", b)

#Students mark calculation
tamil = 90
english = 85
maths = 95
total = tamil + english + maths
print("Total Marks:", total)

#Calculate average
a = 80
b = 90
c = 100
average = (a + b + c) / 3
print("Average:", average)

#Finding data type of variable
name = "Jeevitha"
age = 20
mark = 95.5
passed = True

print(type(name))
print(type(age))
print(type(mark))
print(type(passed))

#Programs
#1)Calculate rectangle
length = 10
breadth = 5
area = length * breadth
print("Area:", area)

#2)Convert celsius to fahrenheit
celsius = 37
fahrenheit = (celsius * 9/5) + 32
print("Fahrenheit:", fahrenheit)

#3)Calculate simple interest
p = 1000
r = 5
t = 2
si = (p * r * t) / 100
print("Simple Interest:", si)
