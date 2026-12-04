# Logical operators are used to combine two or more conditions. They return either True or False.  and or not

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("AND:", a < b and b > 15)   #both conditions true o/p:true

print("OR:", a > b or b > 15)

print("NOT:", not(a > b))
