# Python String Data Type – str

# 0 Overview
# 1 What Is a String?
# 2 Creating Strings
# 3 Single Quotes, Double Quotes and Triple Quotes
# 4 String Characteristics
# 5 Creating String Variables
# 6 Checking Data Types Using type()
# 7 Strings and Characters
# 8 String Length Using len()
# 9 String Indexing
# 10 String Slicing
# 11 String Concatenation
# 12 String Repetition
# 13 Membership Operators
# 14 String Immutability
# 15 Useful Built-in Functions and Methods
# 16 String Formatting
# 17 Escape Characters
# 18 Type Conversion
# 19 Strings and Other Data Types
# 20 Common Errors
# 21 When to Use Strings
# 22 Summary








# 1 What Is a String?

# A string is a sequence of characters used to store text.

# Characters can include:

# * Letters: Issa, Python

# * Numbers: 12345

# * Symbols: @, #, !

# * Spaces: Hello World

# In Python, strings have the data type str.

# Examples:

# name = "Issa"
# language = "Python"
# message = "Hello World"
# number = "12345"
# print(type(name))      # <class 'str'>
# print(type(language))  # <class 'str'>
# print(type(number))    # <class 'str'>

# Important:

# Even though “12345” contains numbers, it is a string because it is surrounded by quotation marks.


# 2 Creating Strings

# You can create a string by placing text inside quotation marks.

# Examples:
# name = "Issa"
# country = "Iraq"
# language = "Python"

# You can also create an empty string:
# empty = ""
# print(name)
# print(country)
# print(language)
# print(empty)

# 3 Single Quotes, Double Quotes and Triple Quotes

# Python supports three ways of creating strings.

# 3.1 Single Quotes (' ')

# name = 'Issa'
# print(name)

# 3.2 Double Quotes (" ")

# name = "Issa"
# print(name)



# 3.3 Triple Quotes (''' ''' or """""")

# Triple quotes allow you to create multiline strings.

# message = """Hello Issa,
# Welcome to Python.
# Keep learning."""
# print(message)

# Important:

# Single and double quotes work the same way.

# Triple quotes are useful when writing text across multiple lines.


# 4 String Characteristics

# Strings have several important characteristics.

# 1 Strings are ordered

# Each character has a specific position (index).

# text = "Python"
# print(text[0])  # P
# print(text[1])  # y
# print(text[5] # n




# 2 Strings allow duplicate characters

# The same character can appear more than once.

# text = "Hello"
# # The letters (l) and (oo) and (ee) appears twice.

# 3 Strings support indexing
# You can access an individual character using its index.
# text = "Python"
# print(text[2])  # t

# 4 Strings support slicing
# You can extract part of a string using a range of indexes.
# text = "Python"
# print(text[0:3])  # Pyt
# 5 Strings can contain letters, numbers, and symbols

# A string can contain different types of characters.

# text = "Issa123!"
# print(text)  # Issa123!










# 6 Strings are immutable (not changeable)

# Strings are immutable, which means you cannot directly change an individual character inside an existing string.

# Example

# text = "Python"
# text[0] = "J"  # Trying to change P to J with this command
# # This causes an error because strings are immutable.

# Why?
# Because Python does not allow you to change individual characters inside an existing string.
# Remember: Immutable means that a string cannot be changed/modified directly after it is created.
# 7 Strings can contain spaces

# Spaces are characters too, and they are included in the string.

# text = "Hello World"
# print(text[5])  # A space
# print(len(text))  # 11

# 8 Strings can be combined using concatenation

# You can combine two or more strings using the + operator.

first_name = "Issa"
last_name = "Ali"
full_name = first_name + " " + last_name
print(full_name)  # Issa Ali


# 5 Creating String Variables

# You can store strings inside variables.

name = "Issa"
username = "issa123"
password = "Python@123"
country = "Kurdistan region of Iraq"
# Python automatically identifies the data type.
print(type(name))      # <class 'str'>
print(type(username))  # <class 'str'>





# 6 Checking Data Types Using type()

# Use type() to identify the data type of a variable.

name = "Issa"
age = 26
height = 173.5
print(type(name))  # <class 'str'>
print(type(age))  # <class 'int'>
print(type(height))# <class 'float'>




# 7 Strings and Characters

# A string is made up of individual characters.

# Example:

# word = "PYTHON"

# P = Character 
# Y = Character 
# T = Character
# H = Character 
# O = Character 
# N = Character

# The entire word “PYTHON” is a string.
# Each individual letter is a character (a string of length 1).

# Python does not have a separate character data type.





# 8 String Length Using len()

# len() returns the number of characters in a string. how many characteres are in that string.
# Spaces are also counted as characters.


name = "Issa"
print(len(name))  # 4


message = "Hello World"
print(len(message))


password = "Python 123"
print(len(password)) # 10







# 9 String Indexing

# Indexing allows you to access an individual character inside a string.

# Python starts counting from zero.

# word = "PYTHON"

# Positive indexing:
# P = 0 
# Y = 1
# T = 2
# H = 3
# O = 4
# N = 5
# print(word[0])  # P
# print(word[1])  # Y
# print(word[2])  # T
# print(word[3])  # H
# print(word[4])  # O
# print(word[5])  # N

# Negative indexing:

# P = -6
# Y = -5
# T = -4
# H = -3
# O = -2
# N = -1

# print(word[-1])  # N
# print(word[-2])  # O
# print(word[-3])  # H

# Remember:

# Positive indexing starts from 0 on the left.
# Negative indexing starts from -1 on the right.
# Use [] to access characters, not {}.


# call = 770
# print(call[0])
# TypeError: 'int' object is not subscriptable

call_me = "don't call me"

print(call_me[0])





# 10 String Slicing

# Slicing allows you to extract a section of a string.

# Syntax:

# string[start:end:step]

# start = Where slicing begins.
# end = Where slicing stops (not included).
# step = How many positions to move each time.



# Example:

phone = "Iphone"

print(phone[0:4])

# Remember:

# The ending position is not included.






# 10.1 Omitting Start

# If you leave the start position empty,

# Python starts from the beginning.


laptop ="macbook"
print(laptop[:4])
print(laptop[:7])



# 10.2 Omitting End

# If you leave the ending position empty,

# Python continues until the end.

# print(word[2:])  # THON # from the starting point to the end

city = "Erbil"
print(city[2:])


# 10.3 Omitting Both

# print(word[:])  # PYTHON

car = "fordf150"
print(car[:])

# 10.4 Using Negative Indexing

# print(word[-3:])  # HON
# print(word[:-2])  # PYTH

# 10.5 Using Step

# Step determines how many positions Python skips.

# print(word[::1])   # PYTHON
# print(word[::2])   # PTO
# print(word[::3])   # PH

book ="middle east"
print(book[6::2])




# 10.6 Reversing a String

# A negative step moves backwards.

# print(word[::-1])  # NOHTYP

# Remember:

# Indexing extracts one character.

# Slicing extracts multiple characters.





# 11 String Concatenation

# Concatenation means joining strings together.

# The + operator combines strings.

first_name = "Issa"
last_name = "Ali"
full_name = first_name + last_name
print(full_name)  # IssaAli

# You can also add spaces:

full_name = first_name + " " + last_name
print(full_name)  # Issa Ali

# Another example:

first = "Cyber"
second = "Security"
result = first + " " + second
print(result)  # Cyber Security

# Important:
# You cannot directly concatenate a string and an integer.
age = 26
# message = "My age is " + age  # TypeError


# Convert the integer into a string:
age = 26
message = "My age is " + str(age)
print(message)  # My age is 26


current_year = 2026

# this_year = "we will do that in" + current_year # TypeError

this_year = " we will do that in" + " " + str(current_year)
print(this_year)




# 12 String Repetition

# The * operator repeats a string multiple times.

word = "Python "
print(word * 3)  # Python Python Python
word = "Python"
print(word * 3)  # PythonPythonPython

no_answer = "Nooooo"
print(no_answer*10)


# Another example:

# symbol = "*"
# print(symbol * 10)  # **********

plus_symbol = "+"
print(plus_symbol*15)

# Important:
# * repeats strings.
# + joins strings.




# 13 Membership Operators

# Membership operators check whether a character or substring
# exists inside a string.
# (What is a substring : A substring is a smaller part of a string.
# Example:
# text = "Python"
# print(text[0:3])  # Pyt
# Here:
# * "Python" is the original string.
# * "Pyt" is the substring.
# Simply: A substring is a sequence of characters taken from a string.)


# Python has two membership operators:

# in
# not in


# 13.1 in

# Returns True if the specified value exists inside the string. Otherwise, returns False.



# 13.2 not in

# Returns True if the specified value does not exist inside the string. Otherwise, returns False.

# Example:
# message = "Hello Python"
# print("Python" in message)      # True
# print("Java" in message)        # False
# print("Python" not in message)  # False
# print("Java" not in message)    # True



android ="galaxy3"
print("3"in android)        # True
print("IOS"in android)      # False
print("k"not in android)    # True
print("lax"not in android)  # False

# All 4 possibilities

# Using in:

# * Value exists → True
# * Value does not exist → False

# Using not in:

# * Value exists → False
# * Value does not exist → True



# Remember:

# * in checks whether something exists.
# * not in checks whether something does not exist.
# * Both operators return either True or False.



# 14 String Immutability

# Strings are immutable.

# This means you cannot directly change individual characters

# after creating a string.

# Example:

# word = "Python"

# # word[0] = "J"  This will produce a TypeError:

# You cannot directly replace P with J.

# However, you can create a new string:

# word = "J" + word[1:]
# print(word)  # Jython

# Important:

# You cannot modify an existing string directly,

# but you can create a new string and assign it to the variable.

# country1 = "Ingland"
# country2 = "Englann" 

# # we want to fix the spelling mistakes

# country1 = "E" + country1[1:] 
# print(country1)

# country2 = country2[:6] + "d"
# print(country2)






# 15 Useful Built-in Functions and Methods

# Python provides several functions and methods for working with strings.




# 15.1 len()

# Returns the number of characters in a string.
# Even a space is a character

word = "Python"
print(len(word))  # 6s

name = "issa assi ali"
print(len(name))


# 15.2 lower()
# Converts all letters into lowercase.
word2 = "PYTHON"
print(word2.lower())  # python

name2 = "ISSA ASSI ALI"
print(name2.lower())




# 15.3 upper()

# Converts all letters into uppercase.
# word2 = "python"
# print(word2.upper())  # PYTHON


name3 = "issa assi ali"
print(name3.upper())

# 15.4 capitalize()

# Makes the first character uppercase

# and the remaining characters lowercase.

# word = "hello python"
# print(word.capitalize())  # Hello python


thesentence = "issa is his name"
print(thesentence.capitalize())


# 15.5 title()

# Converts the first letter of each word into uppercase.

# message = "hello world"
# print(message.title())  # Hello World


thesentence2 = "my name is issa"
print(thesentence2.title())



# 15.6 swapcase()

# Changes uppercase letters to lowercase

# and lowercase letters to uppercase.

# word = "PyThOn"
# print(word.swapcase())  # pYtHoN

boss = "Dana White"
print(boss.swapcase())

brand = "tELEGRAM"
print(brand.swapcase())



# 15.7 strip()
# Removes whitespace from the beginning and end of a string.
# message = "   Hello Python   "
# print(message.strip())  # Hello Python

test = "     the doctor      "
print(test)
print(test.strip())



# 15.8 lstrip()
# Removes whitespace from the left side.
# message = "   Hello Python"
# print(message.lstrip())  # Hello Python
test2 ="     the doctor"
print(test2)
print(test2.lstrip())



# 15.9 rstrip()
# Removes whitespace from the right side.
# message = "Hello Python   "
# print(message.rstrip())  # Hello Python

test3 ="the doctor      "
print(test3)
print(test3.rstrip())



# 15.10 replace()

# Replaces part of a string with another value.

# like = "I like Java"
# result = like.replace("Java", "Python")
# print(result)  # I like Python

favpl = "i love c++"
print(favpl)

favplcorrect = favpl.replace("c++", "python")
print(favplcorrect)

favfood= "i love pasta"
print(favfood)

favfoodcor = favfood.replace("pasta","fish")
print(favfoodcor)




# 15.11 find()

# Returns the index of the first occurrence of a substring.
# Returns -1 if the substring is not found.

# word = "Python Programming"

# print(word.find("P"))           # 0
# print(word.find("Programming")) # 7 it telles where the first character starts
# print(word.find("Java"))        # -1 when it doesn't exixst

slaw = "zor bashm"
print(slaw.find("b"))
print(slaw.find("bashm"))



# 15.12 count()

# Counts how many times a character or substring appears.

# word = "banana"
# print(word.count("a"))  # 3
# print(word.count("n"))  # 2

word22 = "issa assi ali"
print(word22.count("a"))
print(word22.count("s"))




# 15.13 startswith()

# Checks whether a string starts with a specific value.

# message = "Hello Python"
# print(message.startswith("Hello"))   # True
# print(message.startswith("Python"))  # False


book ="spider man"

print(book.startswith("spider"))
print(book.startswith("bat"))


# 15.14 endswith()

# Checks whether a string ends with a specific value.

# filename = "report.pdf"
# print(filename.endswith(".pdf"))  # True
# print(filename.endswith(".txt"))  # False

book22 = "batman"
print(book22.endswith("man"))
print(book22.endswith("snow"))





# 15.15 split()

# Divides a string into a list of smaller strings.

# message = "Hello Python World"
# result = message.split()
# print(result)  # ['Hello', 'Python', 'World']

variable22 = "sunday monday friday"
variable221 = variable22.split()
print(variable221)

# You can also specify a separator:

# date = "18-11-2026"
# result = date.split("-")
# print(result)  # ['18', '11', '2026']

var2="ahmad mhmad jason"
var22= var2.split("__")
print(var22)



# 15.16 join()

# Joins multiple strings together using a separator.

# words = ["Hello", "Python", "World"]
# result = " ".join(words)
# print(result)  # Hello Python World

# Another example:

# result = "-".join(words)
# print(result)  # Hello-Python-World




# 15.17 isalpha()

# Returns True if all characters are alphabetic

# and the string is not empty.

# word = "Python"
# print(word.isalpha())  # True
# word = "Python123"
# print(word.isalpha())  # False



alman = "slawbram"
alman2 ="slaw2"

# we want to know if alman's value characteres are all alphabet or not

print(alman.isalpha())
print(alman2.isalpha())



# 15.18 isdigit()

# Returns True if all characters are digits

# and the string is not empty.

# number = "12345"
# print(number.isdigit())  # True
# number = "123abc"
# print(number.isdigit())  # False


yaban = "1000000"
yaban2 = "1000000 km"

# we want know if yaban's vaule characteres are all didgit or not

print(yaban.isdigit())
print(yaban2.isdigit())




# 15.19 isalnum()

# Returns True if all characters are letters or digits

# and the string is not empty.

# username = "Issa123"
# print(username.isalnum())  # True
# username = "Issa@123"
# print(username.isalnum())  # False


korya = "100km"
korya2= "     "

# we want know if korya's value characteres are all letters or digits OR they are empty


print(korya.isalnum())
print(korya2.isalnum())



# 15.20 isspace()

# Returns True if all characters are whitespace

# and the string is not empty.

# message = "   "
# print(message.isspace())  # True
# message = "Hello"
# print(message.isspace())  # False


german = "     "
german2 = "     .     "

print(german.isspace())
print(german2.isspace())



# 15.21 islower()

# Checks whether all cased letters are lowercase.

# word = "python"
# print(word.islower())  # True


swiss = " country"
swiss2 = "counTry"

print(swiss.islower())
print(swiss2.islower())


# 15.22 isupper()

# Checks whether all cased letters are uppercase.

# word = "PYTHON"
# print(word.isupper())  # True


russia = "ISSA"
russia2 = "ISsA"

print(russia.isupper())
print(russia2.isupper())


# Remember:

# String methods help you search, modify, examine and organize text.
# Most string methods return a new string instead of changing the original.






# 16 String Formatting

# String formatting allows you to insert variables into a string.


# 16.1 f-strings

# The main idea is that we use f-strings when we want Python to insert 
# a variable’s current value into a sentence automatically.

# An f-string allows us to insert variables directly into a string using {}.

# We put the letter f before the quotation marks and write the variable inside {}.

# Example 1 – Temperature

# Imagine we want to display today’s temperature.

# Instead of writing the temperature directly into the sentence, 
# print("Today's temperature is 25 degrees.") 
# we store it in a variable.
# temperature = 25
# print(f"Today's temperature is {temperature} degrees.")

# Output:
# Today's temperature is 25 degrees.


# Why use an f-string?

# Imagine tomorrow the temperature changes to 30 degrees.
# We only need to change the variable or maybe it automatically chnage:

# temperature = 30
# print(f"Today's temperature is {temperature} degrees.")

# Output:
# Today's temperature is 30 degrees.

# We don’t need to rewrite the sentence. 
# Python automatically inserts the variable’s current value wherever we put {temperature}.

# Remember:

# * f before the quotation marks tells Python to use an f-string.
# * {} tells Python where to insert a variable’s value.
# * When the variable changes, the displayed value changes automatically.


hightempkurd = 30
lowtempkurd = -20
print(f"todays tempurutue in kurdistan will be.. the highst {hightempkurd} and the lowest {lowtempkurd}")



# Example 2 – Performing Calculations

# We can also perform calculations inside {}.

# Imagine we want to calculate the combined price of Bitcoin and Ethereum.

# bitcoin = 95000
# ethereum = 3200
# print(f"Combined price: ${bitcoin + ethereum}")

# Output:

# Combined price: $98200
# Python calculates bitcoin + ethereum and inserts the result into the string.
# Why use an f-string?

# Instead of calculating the result manually and writing it into the sentence, Python does the calculation automatically.


apple = 5 
tesla = 10
amazon = 5 

# if we want to get the last number we should'nt do that

apple = 5
tesla = 10
amazon = 5

total = apple + tesla + amazon

print("The total is:", total)

# the eaisier way is to use f-string 

print(f"the total value is { apple + tesla + amazon}")



# Example 3 – Inserting Multiple Variables

# Imagine we want to display someone’s name and age in one sentence.

# Instead of writing their information directly into the sentence, we store them in variables.

# name = "Issa"
# age = 26
# print(f"My name is {name} and I am {age} years old.")

# Output:

# My name is Issa and I am 26 years old.

# Why use an f-string?

# We can insert multiple variables into the same sentence.
# Python automatically replaces each {} with the current value of its variable.

currentboss = "Dana White"
currrentage = 50

print(f"the current boss is {currentboss} and his age is {currrentage}")



# 16.2 format()

# Another way to insert variables into strings is using .format().
# name = "Issa"
# age = 26
# message = "My name is {} and I am {} years old.".format(name, age)
# print(message)

# Output:
# My name is Issa and I am 26 years old.
# Remember:

# * {} indicates where the values will be inserted.
# * .format(name, age) provides the values in order.
# * The first {} receives name, and the second {} receives age.
# 16.3 % Formatting

# An older way to insert variables into strings using %s for strings and %d for integers.

# name = "Issa"
# age = 26
# message = "My name is %s and I am %d years old." % (name, age)
# print(message)

# Output:

# My name is Issa and I am 26 years old.


# Remember:

# * %s is used for strings.
# * %d is used for integers.
# * % followed by variables provides the values in order.

# f-strings are generally the easiest and most readable option.



# 17 Escape Characters

# Escape characters allow you to include special characters inside strings.

# 17.1 New Line (\n)

print("kurdistan\niraq")
# 17.2 Tab (\t)

print("kurdistan\tiraq")
# 17.3 Backslash (\\)
print("Kurdistan\\Iraq")
# 17.4 Single Quote (')
print("\'kurdistan\'iraq")
# 17.5 Double Quote (")
print("\"kurdistan\" iraq")
# 17.6 Raw Strings (r””)
print(r"Kurdistan\Iraq")







# 18 Type Conversion

# Type conversion means changing a value from one data type to another.


# 18.1 Convert to String Using str()

# Converts a suitable value into a string.

# age = 26
# age = str(age)
# print(age)       # 26
# print(type(age)) # <class 'str'>


year = 2026
print(type(year))
year = str(year)
print(year)
print(type(year))




# 18.2 Convert a String to Integer

# You can convert a numeric string into an integer.

# number = "100"
# number = int(number)
# print(number)       # 100
# print(type(number)) # <class 'int'>


price = "1000"
print(type(price))
price = int(price)
print(type(price))


# 18.3 Convert a String to Float

# You can convert a suitable numeric string into a float.

# number = "10.5"
# number = float(number)
# print(number)       # 10.5
# print(type(number)) # <class 'float'>

# Important:

# You cannot convert an ordinary text string such as “Hello” to 
# directly into an integer or float.








# 19 Strings and Other Data Types

# Python allows some operations between strings and other data types.

# String and Integer

# You cannot directly add a string and an integer.

# age = 26
# # result = "Age: " + age  # TypeError

# Convert the integer into a string:

# age = 26
# result = "Age: " + str(age)
# print(result)  # Age: 26

# String and Float

# You cannot directly concatenate a string and a float.

# price = 10.5
# # result = "Price: " + price  # TypeError

# Convert the float into a string:

# price = 10.5
# result = "Price: " + str(price)
# print(result)  # Price: 10.5


# String and String

# You can combine two strings using +.

# first = "Cyber"
# second = "Security"
# result = first + " " + second
# print(result)  # Cyber Security

region = "kurdistan"
country = "iraq"
toghter = region+" " + country
print(toghter)






# 20 Common Errors

# 20.1 TypeError

# Happens when you perform an unsupported operation

# between different data types.

age = 26

# print("Age:    " + age)  # TypeError
# currect ways 

print("age:\t",age)
# or
print(f"age:\t{age}")




# 20.2 IndexError

# Happens when you try to access an index that does not exist.
# word = "Python"
# # print(word[10])  # IndexError

# 20.3 ValueError

# Happens when a conversion cannot be performed.
# # number = int("Hello")  # ValueError

# 20.4 String Immutability Error

# Happens when you try to modify an individual character.
# word = "Python"
# # word[0] = "J"  # TypeError
# 20.5 Forgetting Quotation Marks

# Text must be surrounded by quotation marks.

# # name = Issa  # NameError if Issa is not defined
# name = "Issa"




# 21 When to Use Strings

# Use str when storing:

# Personal information:
# * Names * Countries * Addresses * Email addresses

# Cybersecurity:
# * Usernames * Passwords * IP addresses * Domain names
# * URLs * File names * Log messages * Error messages
# * Network protocols * Security alerts

# Programming:
# * Messages * Comments * Text files * Input and output




# 22 Summary

# * str is the data type used to store text.
# * Strings are created using single, double, or triple quotation marks.
# * Strings are ordered, support indexing and slicing, and allow duplicate characters.
# * len() returns the number of characters, including spaces.
# * Strings are immutable, meaning individual characters cannot be changed directly.
# * + joins strings, while * repeats strings.
# * in and not in check whether a value exists inside a string.
# * String methods help search, modify, and examine text, such as lower(), upper(), replace(), and split().
# * f-strings insert variables and calculations directly into strings.
# * Escape characters represent special characters, such as \n, \t, and \\.
# * Raw strings (r"") treat backslashes as literal characters.
# * Type conversion allows you to convert between strings and other data types using str(), int(), and float().
# * A TypeError can occur when you perform an unsupported operation between different data types.
# * Strings are widely used for storing text, usernames, passwords, IP addresses, URLs, file names, and security logs.

# Remember: Strings are essential for handling text in Python and are widely used in cybersecurity.