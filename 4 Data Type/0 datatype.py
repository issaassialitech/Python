# Python Data Types

# 0 Overview
# 1 What are Data Types?
# 2 Checking Data Types (type())
# 3 Numeric Data Types (int, float, complex)
# 4 String Data Type (str)
# 5 Boolean Data Type (bool)
# 6 None Data Type (NoneType)
# 7 Collection Data Types
# 8 Important Differences Between Data Types
# 9 Changing Data Types (Type Conversion)
# 10 Important Notes








# 1 What are Data Types?

# A data type defines the kind of value that a variable stores.

# Python uses data types to understand what kind of information it is working with
# and what operations can be performed on that information.


# Examples:

# name = “Issa”           * “Issa” is a String (str).
# age = 26                     * 26 is an Integer (int).
# height = 1.73              * 1.73 is a Float (float).
# is_student = True      * True is a Boolean (bool).











# 2 Checking Data Types (type())

# Python provides a built-in function called type() to check the data type of a value or variable.

# Example:

name= "Issa"
age = 26
height = 1.73

# If we want o know what datatype name or age or height variables have we do

print(type(name))
print(type(age))

# Output:

# <class ‘str’>
# <class ‘int’>
# <class ‘float’>

# Remember:

# type() tells you what data type a value or variable belongs to.











# 3 Numeric Python Data Types

# Python has three main numeric data types:

# 1 int (Integer)
# 2 float (Floating-point number)
# 3 complex (Complex number)




# 1 int (Integer)

# An integer is a whole number without a decimal point.

# Examples:
# age = 26
# temperature = -5
# number = 100

# Integers can be positive, negative, or zero.


# 2 float (Floating-point number)

# A float is a number that contains a decimal point.

# Examples:
# height = 1.73
# weight = 75.5
# temperature = -2.5
# number = 10.0

# can be 10.0 and negative too


# 3 complex (Complex number)

# A complex number contains a real part and an imaginary part.

# In Python, the imaginary part uses the letter j.

# Example:

# number = 3 + 5j


# int = Whole numbers.
# float = Decimal numbers.
# complex = Numbers with real and imaginary parts.











# 4 String Data Type (str)

# A String is a sequence of characters used to represent text.

# Strings are created using single quotes (’ ’) or double quotes (” “).


# Strings can contain:

# * Letters: “Python”
# * Numbers: “123”
# * Symbols: “@#$”
# * Spaces: “Hello World”

# Numbers inside quotation marks are Strings, not numeric values.

number1 = "25"
number2 = 25

print(type(number1))
print(type(number2))












# 5 Boolean Python Data Type (bool)

# A Boolean is a data type that has only two possible values:

# True
# False

# Booleans are commonly used in conditions and decision-making.

is_student = True
is_married = False

print("issa is married", is_married, sep=" - ")
print(type(is_married))


print(is_student == False )
print(is_married == True)


alive = True
not_alive = False




# Python is case-sensitive. 

# True  = Correct
# False = Correct

# true  = Incorrect
# false = Incorrect

# boolean doesn't need "" or ()

# True=1
# False=0

print(type(True))
print(type(False))











# 6 None Python Data Type (NoneType)

# None represents the absence of a value.

# It means that a variable currently has no value assigned to it.

# Example:

result = None

print(result)

print(type(result))


# None is different from:
# 0       # Integer
# “”      # Empty string
# False   # Boolean

# None means no value.









# 7 Collection Python Data Types

# Python has several data types that can store multiple values.

# The main collection data types are:

# 1 list
# 2 tuple
# 3 set
# 4 dic

# 3 range
# 4 dict
# 5 set
# 6 frozenset





# 1 list

# A list stores multiple values in a single variable.

# Lists use square brackets [ ].

# Example:

fruits = ["Apple","Banana","orange"]

print(fruits)

print(type(fruits))

# Notes

# Lists are ordered and changeable (mutable).

# They allow duplicate values.

# Example:
numberss = [10, 20, 20, 30]
print(numberss)
# Output:
# [10, 20, 20, 30]

# We can have a numeric data and string data in the list data type values
names = { "Ahmad","Ali"}
numbersss = { 1 ,30, 30.5 ,}
mixed = ["table", 18, True, None]


duty = ["book","video game", 27 , True]

print(duty)
print(type(duty))






# 2 tuple

# A tuple stores multiple values in a single variable.

# Tuples use parentheses ( )

# Example:

fruitss = ("apple", "lemon",)

print(fruitss)
print(type(fruitss))



# Tuples are ordered and unchangeable (immutable).

# They allow duplicate values.

# Example:

codes = (10,15,10,25 )
print(codes)
print(type(codes))
      
      
      
# List vs Tuple

# The main difference is mutability (changeability).

# 1 List

# * Uses square brackets [ ].
# * Mutable (Changeable).
# * You can add, remove, or modify elements.

# 2 Tuple

# * Uses parentheses ( ).
# * Immutable (Unchangeable).
# * You cannot add, remove, or modify elements.


# in list you can chnage, and add and reomove after creating a list 
# but you can not chnage anything after creating a tuble


# 3 Similarities of lsit and tuble

# Both:

# * Are ordered.
# * Allow duplicate values.
# * Support indexing and slicing.
# * Can contain different data types.

# Remember:

# List = Mutable.

# Tuple = Immutable.


# what are Support indexing and slicing.

# Indexing = Accessing one item using its position.

# fruitssss = ["Apple", "Banana", "Orange"]
# print(fruits[0])

# Output: Apple




# Slicing = Taking multiple items from a collection.

# fruitsssss = ["Apple", "Banana", "Orange"]
 #                0           1          2
# print(fruits[0:2])

# Output: ["Apple", "Banana"]


# Slicing follows this structure:

# [start : stop : step]

# * 0 = Start at index 0.
# * 2 = Stop before index 2.
# * 3 = Move 3 positions at a time.

# The same works with tuples.

# Remember:

# * Indexing = Get one item.
# * Slicing = Get multiple items.

# No matter whether you’re using a List [ ] or Tuple ( ), 
# you always use square brackets [ ] for indexing and slicing.

# Indexing: print(friends[0]) → Gets one item.
# Slicing: print(friends[0:2]) → Gets multiple items.

# Remember:

# () → Used to create a tuple.
# [] → Used to create a list AND access items through indexing and slicing.


friends = ["shapol","Amanj","Mhamad","karzan"]
unfriends = ("zanyar","zryan","ahmad","abbas")


print(friends[0:2])
print(unfriends[0])
print(unfriends[0:2:])

# output = happy birthday ahmad
print("happy birthday",unfriends[2])

# you guys zryan and abbas are fired
print("you guys",unfriends[1:4],"are fired")






# 3 set

# A set stores multiple unique values.

# Sets use curly brackets { }.

# Example:

# numbers = {10, 20, 30, 40}

# print(numbers)
# print(type(numbers))

# Output:
# {10, 20, 30, 40}
# <class ‘set’>

#  Important:

# * Sets are unordered.
# * Sets are changeable.
# * Duplicate values are automatically removed.

# Example:

# numbers = {10, 20, 20, 30, 30}

# print(numbers)

# Output:
# {10, 20, 30}

# A set does not guarantee a particular display order.


settest ={100,"test", False}

print(settest)
print(type(settest))
# print(settest[0]) # sets don’t support indexing or slicing.




# 4 dict (Dictionary)

# A dictionary stores data in key-value pairs.
# Dictionaries use curly brackets { }.

dicttest = {"key":"value"} # (it can be any data type no just string)
print(dicttest)
print(type(dicttest))


company90 = {"name":"Apple","type":"technology","age":50}

print(company90)

emp300 = {"name":"Issa","sex":"male","status":True}
print(emp300)


favcar = {"Brand":"Ford","Model":"Lariat","year":2026}

print(favcar)
print(type(favcar))



# person = {
# “name”: “Issa”,
# “age”: 26,
# “country”: “Iraq”
# }

# print(person)
# print(type(person))
# Output:

# {‘name’: ‘Issa’, ‘age’: 26, ‘country’: ‘Iraq’}
# <class ‘dict’>

# Important:

# Ech value has a key.
# Keys are used to access their corresponding values.
# Dictionaries are ordered and changeable.
# Keys must be unique.

# Example:
# print(person[“name”])
# Output:
# Issa


print(favcar["Brand"])