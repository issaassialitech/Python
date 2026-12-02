# Python Variables

# 1 what is a variable?
# a variable is a name you create to store a value,
# so you can later use it in your code

# think about it like a box that you put a label on it,
# and then you put anything you want in that box,
# and then you can use that data inside the box anywhere you want 
# and you can't put out all the data in that varible and put new data.





# 2 Creating Variables (Assignment)

# Assignment means giving a value to a variable.
# We use the equal sign = (assignment operator) to assign a value.

# variable_name = value

# Example:

name = "Issa"
age = 26
height = 175

# Important:
# = is called the assignment operator.
# It assigns a value to a variable.
# Python creates a variable when you assign a value to it.







# 3 Variable Naming Rules

# Python has rules for naming variables.

# 1 Names can contain letters, numbers, and underscores.
# 2 Names cannot start with a number.
# 3 Names cannot contain spaces.
# 4 Names are case-sensitive.
# 5 Python keywords cannot be used as variable names.

# Valid examples:

# name = "Issa"
# my_age = 26
# age2 = 26
# user_name = "Ali"

# Invalid examples:

# 2age = 26
# my age = 26
# class = "Python"

# Remember:
# age and Age are two different variable names.








# 4 Changing Variable Values (Reassignment)

# You can change a variable’s value by assigning a new value to it.

# Example:

age = 25
age = 26
print(age)

# Output:
# 26
# The second assignment changes the value associated with age.








# 5 Multiple Variable Assignment

# Multiple variable assignment allows you to assign the same value..
# to multiple variables in a single line.


# Example

# we don't have to assign it that way..
x = 10
y = 10
z = 10
# we assign it 
x = y = z = 10


# and if we printit
print(x)
print(y)
print(z)

# Output:
# 10
# 10
# 10


# How does it work?

# Python assigns the value 10 to all three variables:

# x gets 10
# y gets 10
# z gets 10

# Another Example

# a = b = c = "Hello"
# print(a)
# print(b)
# print(c)

# Output:

# Hello
# Hello
# Hello

# All three variables contain the same value: "Hello".

# Instead of assigning the same value to each variable separately,
# you can use multiple variable assignment to do it in one line.

# The important thing: x = y = z = 10 means all three variables receive the value 10.

silas = issa = "issa assi"
print(silas)
print(issa)








# 6 Assigning Multiple Values

# You can assign different values to multiple variables in one line.

# Example:

name, age, city = "Issa", 26, "Sulaymaniyah"

print(name)
print(age)
print(city)

# Output:

# Issa
# 26
# Sulaymaniyah

# comma between the variable names, name, age, city =
# and quote and comma between the strings. "Issa", 26, "Sulaymaniyah"


name,age,height="issa",26,"175cm"

print(height)






# 7 Printing Variables

# Example:

name = "Issa"
print(name)

# Output:
# Issa


# You can also combine text and variables:

name = "Issa"
print("My name is", name)
# Output:
# My name is Issa

mycity = "Sulaymaniyah"
print("i'm from", mycity)







# 8 Variables vs Strings

# There is an important difference between writing a variable name with and without quotation marks.
# writting the varivles with quotation marks will make it a string.

# Example:

name = "Issa"
print(name)
print("name")

# Output:
# Issa
# name
#  name refers to the variable.
# "name" is a string containing the word name.






# 9 Variable Scope (Introduction) (skipped for now)

# Variable scope determines where a variable can be accessed in a program.

# There are two main types:

# Global Variable : A variable created outside a function.

# Local Variable : A variable created inside a function.

# Example:

name = "Issa"  # Global variable

def greet():
    age = 26  # Local variable
    print(name)
    print(age)
greet()







# 10 Some Common Mistakes

# 1 Using a variable before assigning a value

# print(age) where is the = 

# This causes a NameError if age has not been defined.


# 2 Using spaces in variable names

# my age = 26

# Use underscores instead: my_age = 26

# 3 Forgetting quotation marks around strings

# name = Issa

# Correct: 
name = "Issa"

# 4 Confusing variable names with strings

# name = "Issa"
# print("name")

# This prints name, not name variable
# Correct: 
print(name)