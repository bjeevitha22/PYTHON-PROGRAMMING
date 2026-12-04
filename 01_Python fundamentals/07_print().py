#print() - used to display

print("Hello World")
print(100)    #100
print(10 + 20)  #30

#printing multiple values
name = "Jeevitha"
age = 20

print("Name:", name)
print("Age:", age)

#using sep() 
print("Python", "Java", "C", sep="-")

#Without end
print("Hello")
print("World")

"""
Output
Hello
World
"""

#With end
print("Hello", end=" ")
print("World")

"""
Output
Hello World
"""

#Using escape characters

print("Hello\nWorld")
print("Name:\tJeevitha")

#Using f 
name = "Jeevitha"
age = 20
print(f"My name is {name}")
print(f"My age is {age}")

#Formatting decimal values
price = 99.5678
print(f"Price: {price:.2f}")

#Formatting numbers with space
print(f"{'Name':<10} {'Mark':>5}")
print(f"{'Jeevitha':<10} {95:>5}")
