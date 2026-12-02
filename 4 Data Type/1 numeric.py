# Python Numeric Data Types – int, float and complex

# 0 Overview
# 1 What Are Numeric Data Types?
# 2 Integer (int)
# 3 Float (float)
# 4 Complex (complex)
# 5 Creating Numeric Variables
# 6 Characteristics of Numeric Data Types
# 7 Positive and Negative Numbers
# 8 Checking Data Types Using type()
# 9 Integer vs Float vs Complex
# 10 Arithmetic Operations
# 11 Comparison Operators
# 12 Assignment Operators
# 13 Type Conversion
# 14 Useful Built-in Functions and Attributes
# 15 Numeric Types and Other Data Types
# 16 Common Errors
# 17 When to Use Each Type
# 18 Practical Applications











# 1 What Are Numeric Data Types?

# Numeric data types are used to store numbers and perform mathematical calculations.

# Python has three main numeric data types:

# * int – stores whole numbers.
# * float – stores numbers with decimal points.
# * complex – stores complex numbers with real and imaginary parts.





age = 26
height = 175
number = 3 + 4j

salary=100.00

print(type(age))     # <class 'int'>
print(type(height))  # <class 'float'>
print(type(number))  # <class 'complex'>
print(type(salary))









# 2 Integer (int)

# An integer represents a whole number without a decimal point.

# Examples:

# age = 26
# temperature = -5
# number_of_users = 100

# Integers can be:

# Positive: 10
# Negative: -10
# Zero: 0




# 3 Float (float)

# A float represents a number that contains a decimal point.

# Examples:

# height = 173.5
# price = 19.99
# temperature = -2.5

# Even a number ending in .0 is a float:

# number = 10.0
# print(type(number))  # <class 'float'>


# 4 Complex (complex)

# A complex number contains two parts:

# * Real part – the ordinary number.
# * Imaginary part – the number multiplied by j.

# Examples:

# number = 3 + 4j
# another_number = 2j

# Checking its data type:

# number = 3 + 4j
# print(type(number))  # <class 'complex'>
# Accessing its parts:

# number = 3 + 4j
# print(number.real)  # 3.0
# print(number.imag)  # 4.0

# Important:

# * Python uses j for the imaginary unit.
# * Complex numbers are mainly used in scientific computing, engineering and signal processing.
# * You don’t need to study complex mathematics deeply at this stage.



# 5 Creating Numeric Variables

# You can store all three numeric types in variables.

# age = 26
# weight = 75.5
# complex_number = 3 + 4j

# Python automatically identifies the data type based on the value.






# 6 Characteristics of Numeric Data Types

# Integer (int)

# Stores whole numbers.
# Does not contain a decimal point.
# Can be positive, negative or zero.
# Can represent very large whole numbers.

# Float (float)

# Stores numbers with decimal points.
# Can be positive, negative or zero.
# Useful for measurements and calculations.
# May have small precision limitations because of how computers represent decimal numbers.

# Complex (complex)

# Stores complex numbers.
# Contains real and imaginary parts.
# Uses j to represent the imaginary unit.
# Supports mathematical operations such as addition and multiplication.









# 7 Positive and Negative Numbers

# All three types support positive and negative values.

# positive_int = 10
# negative_int = -10
# positive_float = 5.5
# negative_float = -5.5
# positive_complex = 3 + 4j
# negative_complex = -3 - 4j






# 8 Checking Data Types Using type()

# Use type() to identify a variable’s data type.

age = 26
weight = 75.5
number = 3 + 4j
print(type(age))
print(type(weight))
print(type(number))

# Output:

# <class 'int'>
# <class 'float'>
# <class 'complex'>




# 9 Integer vs Float vs Complex

# Integer (int)
# * Stores whole numbers.
# * Examples: 10, -5, 100
# * Does not contain a decimal point.

# Float (float)
# * Stores decimal numbers.
# * Examples: 10.5, -5.5, 100.0
# * Contains a decimal point.

# Complex (complex)
# * Stores complex numbers.
# * Examples: 3 + 4j, 2j, 5 - 2j
# * Contains real and imaginary parts.




# 10 Arithmetic Operations

# Python supports arithmetic operations with numeric types.

# Operator	Meaning	Example
# +	Addition	10 + 5
# -	Subtraction	10 - 5
# *	Multiplication	10 * 5
# /	Division	10 / 5
# //	Floor division	10 // 3
# %	Modulus (remainder)	10 % 3
# **	Exponentiation	2 ** 3




# Example:

a = 10
b = 3
print(a + b)   # 13
print(a / b)   # 3.333...
print(a // b)  # 3
print(a % b)   # 1
print(a ** b)  # 1000

# or 

resultab= a+b 
print(resultab)  # 13



# * / returns a float when dividing ordinary real numbers.
# * // performs floor division.
# * % returns the remainder.
# * ** raises a number to a power.
# * Complex numbers support +, -, *, / and **.
# * Complex numbers do not support // or %.
# 11 Comparison Operators

# Comparison operators compare numbers and return either True or False.

# Operator	Meaning
# ==	Equal to
# !=	Not equal to
# >	Greater than
# <	Less than
# >=	Greater than or equal to
# <=	Less than or equal to

# Example:

age = 26
minimum_age = 18
print(age > minimum_age)   # True
print(age == minimum_age)  # False

# Important: Complex numbers support equality comparisons (== and !=), but not ordering comparisons such as > and <.










# 12 Assignment Operators

# Assignment operators are used to assign values to variables or update their existing values.

# Why Do We Need Assignment Operators?

# Imagine you have a variable containing 100, and you want to increase its value to 105.

# You can do this using the basic assignment operator:
# X = 100
# X = 105 
# Print(x). Output = 105 
# Or 
# x = 100
# x = x + 5
# print(x)  # 105


# Here is what happens:

# x = 100 stores the value 100 in x.
# x = x + 5 takes the current value of x, adds 5, and stores the new result back in x.
# Now x contains 105.

# Notice that we use x on both sides of the assignment.




# We can write the same operation more simply:

# x = 100
# x += 5
# print(x)  # 105

# Both examples produce exactly the same result.

# So why use +=?

# Because assignment operators provide a shorter and cleaner way to update existing variables 
# without repeatedly writing the variable’s name in the calculation.


# This becomes especially useful when updating values repeatedly, such as:

# Increasing login attempts.
# Decreasing remaining attempts.
# Updating account balances.
# Increasing or decreasing scores.
# Updating counters in loops.








# 12.1 Basic Assignment (=)

# The = operator assigns a value to a variable.







# 12.2 Addition Assignment (+=)

# Adds a value to the variable’s current value and stores the result back in the same variable.

attempts = 5
attempts += 1
print(attempts)  # 6

# This is equivalent to:
# attempts = attempts + 1

# Another example:
balance = 100
balance += 50
print(balance)  # 150



# another example
agee = 30
print(age)  # 30

# Here, Python stores the value 30 in the variable agee.


# if we want to chnage it to 40 there is 3 way
# 1 updating the variavle 
agee = 30
agee = 40
print(agee)

# 2 varaivle = (X + agee)
agee = 11 + agee
print(agee)

# varaible += X

agee +=100
print(agee)






# 12.3 Subtraction Assignment (-=)

# Subtracts a value from the variable’s current value and stores the result back in the same variable.

health = 100
health -= 20
print(health)  # 80

# This is equivalent to:
# health = health - 20

# Another example:
remaining_attempts = 5
remaining_attempts -= 1
print(remaining_attempts)  # 4


request = 100
request -=9
print(request)  # 91



# 12.4 Multiplication Assignment (*=)

# Multiplies the variable’s current value by another value and stores the result.

price = 10
price *= 3
print(price)  # 30

# This is equivalent to:
# price = price * 3

# Another example: dream example haha

balance = 1000
balance*=10
print(balance)  #10000
balance*=100
print(balance)

balance*=2
print(balance)




# 12.5 Division Assignment (/=)

# Divides the variable’s current value by another value and stores the result.

number = 20
number /= 4
print(number)  # 5.0

# This is equivalent to:

# number = number / 4

# Important: /= produces a float result, even when the division has no remainder.




# 12.6 Quick Reference

# * = Assigns a value.
# * += Adds and updates the variable.
# * -= Subtracts and updates the variable.
# * *= Multiplies and updates the variable.
# * /= Divides and updates the variable.


# Remember: Assignment operators make it easier to update a variable using its existing value.
# One important detail: these operators work with numeric types,
# but some assignment operators also work with other types. For example, += can add text to a string.









# 13 Type Conversion

# Type conversion means changing a value from one data type to another.

# For example, you might have a number stored as a float, but you need to use it as an int.

# Let’s see how it works.





# 13.1 Convert to Integer Using int()

# Imagine you have a variable containing a decimal number:

numberr = 10.8
print(type(number))  # <class 'float'>

# Now, you want to convert it from float to int.

# Use int():

numberr = 10.8
numberr = int(numberr)
print(numberr)       # 10
print(type(numberr)) # <class 'int'>

# What happened?

# Initially, number contained 10.8 (float).
# int(number) converted the value to 10 (int).
# The converted value was stored back in number.

# Important: int() removes the decimal part; it does not round the number.

# You can also convert a numeric string into an integer:

numberrr = "25"
numberrr = int(numberrr)
print(numberrr)       # 25
print(type(numberrr)) # <class 'int'>


# more example of chnaging float and string to integer data type

jj = 99.99
print(jj)
print(type(jj))

# chanaging that float to int

jj=int(jj)
print(jj)
print(type(jj))

kk ="36"
print(kk)
print(type(kk))

kk=int(kk)
print(kk)
print(type(kk))




# 13.2 Convert to Float Using float()

# Imagine you have a variable containing a whole number:

number = 10
print(type(number))  # <class 'int'>

# Now, you want to convert it from int to float.

# Use float():

number9 = 10
number9 = float(number9)
print(number9)       # 10.0
print(type(number9)) # <class 'float'>

# You can also convert a numeric string into a float:

# number = "25.5"
# number = float(number)
# print(number)       # 25.5
# print(type(number)) # <class 'float'>

# 13.3 Convert to Complex Using complex()

# Imagine you have a variable containing an integer:

# number = 10
# print(type(number))  # <class 'int'>

# You can convert it into a complex number using complex():

# number = 10
# number = complex(number)
# print(number)       # (10+0j)
# print(type(number)) # <class 'complex'>

# You can also create a complex number using two values:

# number = complex(3, 4)
# print(number)  # (3+4j)

# Here:

# * 3 is the real part.
# * 4 is the imaginary part.


# 13.4 Important Things to Remember

# * int() converts suitable values into integers.
# * float() converts suitable values into floats.
# * complex() creates complex numbers.
# * int() removes the decimal part; it does not round.
# * You cannot directly convert a complex number into an integer or float using int() or float().
# Converting an invalid string, such as "hello", into a number raises a ValueError.
# “15” it’s a numeric string

# The key idea: You start with a value in one data type,
# convert it, and then Python gives you the value in the new data type.












# 14 Useful Built-in Functions and Attributes

# Python provides built-in functions and attributes that help you work with numeric values.

# 14.1 int()
# Converts a suitable value into an integer.
# number = 10.8
# result = int(number)
# print(result)  # 10

# 14.2 float()
# Converts a suitable value into a float.
# number = 10
# result = float(number)
# print(result)  # 10.0
# 14.3 complex()
# Creates a complex number.
# number = complex(3, 4)
# print(number)  # (3+4j)

# 14.4 type()
# Checks the data type of a value or variable.
# number = 10.5
# print(type(number))  # <class 'float'>







# 14.5 abs()

# Returns a non-negative value representing how far a number is from zero,
# regardless of whether it is positive or negative.

# Examples:
print(abs(-10))  # 10
print(abs(10))   # 10
print(abs(-5))   # 5
print(abs(0))    # 0
print(abs(-100000))

mm = -100
print(abs(mm)) # 100


# Remember: abs() measures the distance from zero. It does not matter whether the number is positive or negative.




# 14.6 round()

# Rounds a number to the nearest whole number or keeps a specific number of digits after the decimal point.

numberrrrr = 5.678
print(round(numberrrrr))     # 6
print(round(numberrrrr, 1))  # 5.7
print(round(numberrrrr, 2))  # 5.68
print(round(numberrrrr, 3))  # 5.678


testround = 10.567
testround2 = 10.444

print(round(testround))
print(round(testround2))



# How does it work?
# round(number) → Rounds to the nearest whole number.
# round(number, 1) → Keeps 1 digit after the decimal point.
# round(number, 2) → Keeps 2 digits after the decimal point.
# round(number, 3) → Keeps 3 digits after the decimal point.
# How does Python decide whether to round up or down?

# Python looks at the digit immediately after the decimal places you want to keep:

# If the digit is 5 or greater, it generally rounds up.
# If the digit is less than 5, it generally keeps the previous digit unchanged.

# For example:

# 5.678 rounded to 1 decimal place becomes 5.7 because the next digit is 7.

# 5.678 rounded to 2 decimal places becomes 5.68 because the next digit is 8.

# Remember: The second argument tells Python how many decimal places to keep.
dd =5.678
print(round(dd))

bb = 5.478
cc = 5.555

print(round(bb,1))
print(round(cc,1))


salary = 100.186

print(round(salary))
print(round(salary,2)) # why 100.19   becuase it 86 and it's like 8.6 so it makes it 9






# 14.7 pow()
# pow() means توان
# Calculates a number raised to a power.

number5 = pow(2, 3)
print(number5)  # 8

# This is equivalent to:

# number = 2 ** 3

lll = pow(10,2)
print(lll)

nn = pow(50,2)
print(nn)
# we have the raised to a power from varaible


# 14.8 divmod()
# divmod() performs division and Returns two values: the quotient and the remainder of a division.

# 1 Quotient (دەرئەنجامی دابەشکردن): How many whole times one number fits into another.

# 2 Remainder (ماوە): What’s left after division.

# result = divmod(10, 3)
# print(result)  # (3, 1)

# Here:

# * 3 is the quotient.
# 1 is the remainder.
# Let’s do it step by step.

# 1 Create the variable

# result = divmod(103, 5)

# Here:

# * result = Variable name.
# * divmod(103, 5) = Divides 103 by 5 and returns two values.

# 2 Print the variable

# print(result)
# Output:
# (20, 3)
# 3 Print them separately

# quotient, remainder = divmod(103, 5)
# print(quotient)
# print(remainder)

# Output:

# 20
# 3

# Remember:

# * Quotient = 20
# * Remainder = 3











# 15 Numeric Types and Other Data Types

# Python allows arithmetic between different numeric types.

# Integer and Float

a = 10
b = 2.5
result = a + b
print(result)       # 12.5
print(type(result)) # <class 'float'>

n = 100
m = 50.50 
nm = n+m
print(nm)

# Integer and Complex

# a = 10
# b = 3 + 4j
# result = a + b
# print(result)       # (13+4j)
# print(type(result)) # <class 'complex'>

# Float and Complex

# a = 2.5
# b = 3 + 4j
# result = a + b
# print(result)       # (5.5+4j)

# You cannot directly perform arithmetic between numbers and strings:

# age = 26
# name = "Issa"
# # print(age + name)  # TypeError

# Convert the string to a number when appropriate.
# testt =("100")
# testt2=(90)

# testt=int("100")

# testt3=testt+testt2
# print(testt3)








# 16 Common Errors

# ValueError

# Happens when Python cannot convert a value into the requested numeric type.
# number = int("hello")



# TypeError

# Happens when an operation is not supported between data types.
# result = 10 + "5"
# It also occurs when trying to convert a complex number directly to an integer or float.

# ZeroDivisionError

# Happens when you divide a number by zero.  result = 10 / 0
# 17 When to Use Each Type



# Use int when storing:

# Age * Number of users * Login attempts
# Port numbers * Number of security alerts
# Packet counts


# Use float when storing:

# Temperature * Weight * Height
# Time measurements * Network speed measurements
# Percentages



# Use complex when working with:

# Scientific calculations
# Engineering calculations
# Signal processing
# Mathematical problems involving imaginary numbers




# Numeric data types (int, float, and complex) do not support indexing or slicing.




