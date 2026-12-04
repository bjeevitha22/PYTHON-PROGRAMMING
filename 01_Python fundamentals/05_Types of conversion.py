#Types : Implicit - Automatically covert and Explicit - We have to convert

#IMPLICIT FUNCTION
#1)Integer to Float
a = 10
b = 5.5
c = a + b
print(c)  #15.5
print(type(c))  #<class 'float'>

#2)Integer and Complex
a = 10
b = 5 + 2j
c = a + b
print(c)   # (5+2j)
print(type(c)) 

#EXPLICIT FUNCTION

# by using int()
#1)Float to Int  

a = 10.8
b = int(a)
print(b)    #10
print(type(b))

#2)String to Integer
a = "100"
b = int(a)
print(b)
print(type(b))

#3)Add two numbers from strings
a = "50"
b = "30"
c = int(a) + int(b)   #80
print(c)

#  by using float()
#1)int to float 
a = 25
b = float(a)
print(b)  #25.0
print(type(b))

# str() convert to string
age = 20
a = str(age)
print(a)  #20
print(type(a))

#2)Combine name and age
name = "Jeevitha"
age = 20
result = name + str(age)
print(result)      #Jeevitha20

#bool() convert to boolean 
a = 0  #False
b = 10  #True
c = ""  #False
d = "Python"  #True
print(bool(a))
print(bool(b))
print(bool(c)) 
print(bool(d))

#complex() creates complex numbers.

a = 10
b = complex(a)
print(b) #(10+0j)
print(type(b)) 
