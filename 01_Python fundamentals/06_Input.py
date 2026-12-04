# input() - User input means getting data from the user

#taking str input
city = input("Enter your city: ")
print("Your city is", city)

#taking int input
age = int(input("Enter your age: "))
print("Your age is", age)

#taking float input
mark = float(input("Enter your mark: "))
print("Mark:", mark)

#Multiple values in one line --- Python also allows you to take two values in a single line using split().

a, b = input("Enter two numbers: ").split()
print(a)
print(b)

a, b = map(int, input("Enter two numbers: ").split())
print("Addition:", a + b)
