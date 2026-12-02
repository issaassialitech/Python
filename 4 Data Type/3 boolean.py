# Python Boolean Data Type – bool

# 0 Overview
# 1 What Is a Boolean?
# 2 The Two Boolean Values
# 3 Creating Boolean Variables
# 4 Checking Data Types Using type()
# 5 Comparison Operators
# 6 Boolean Expressions
# 7 Python Control Flow – Operators, Decisions and Loops
# 8 Logical Operators
# 9 Boolean in Conditional Statements
# 10 
# 10Boolean in Cybersecurity
# 11 Common Errors
# 12 Summary


# 1 What Is a Boolean?

# A Boolean is a data type that represents one of two possible values:

# * True
# * False

# Think of it as a Yes or No answer.

# Imagine someone asks:
# “Are you 26 years old?”
# The answer is either:
# * Yes → True
# * No → False
# That’s the basic idea of Boolean.
# In Python, Boolean values are written as True and False, with capital first letters.

# Example:

# is_adult = True
# is_student = False
# print(is_adult)
# print(is_student)

# Output:
# True
# False



# 2 The Two Boolean Values

# Python has only two Boolean values.

# 2.1 True

# Means something is correct, exists, or is happening.

# is_online = True
# print(is_online)  # True






# 2.2 False

# Means something is incorrect, does not exist, or is not happening.

# is_online = False
# print(is_online)  # False

# Remember:

# * True = Yes
# * False = No




# 3 Creating Boolean Variables

# You can store Boolean values inside variables.

# Example:

# is_logged_in = True
# is_admin = False
# has_permission = True
# print(is_logged_in)
# print(is_admin)
# print(has_permission)




# Here:

# * is_logged_in is a variable storing True.
# * is_admin is a variable storing False.
# * has_permission is a variable storing True.

# Important:

# The variable name doesn’t determine whether something is Boolean. The value stored inside it does.






# 4 Checking Data Types Using type()

# Use type() to identify whether a value is Boolean.

# is_online = True
# is_admin = False
# print(type(is_online))
# print(type(is_admin))

# Output:
# <class 'bool'>
# <class 'bool'>

# Remember:
# bool is the name of Python’s Boolean data type.

# 5 Comparison Operators

# This is where Boolean becomes more interesting.

# Python can compare two values and give us a Boolean result (True or False).

# For example:

# age = 26
# print(age > 18)
# Output:
# True
# Why?
# Because 26 is greater than 18.
# Python checks the condition and returns True.
# Common Comparison Operators

# Operator	Meaning

# ==	Equal to

dollar_price = 170
print(dollar_price == 180)
print(dollar_price==170)

# !=	Not equal to
year = 2026
print(year!=2027)
print(year!=2026)


# >	Greater than

age = 26 
print(age>27)
print(age>25)


# <	Less than

model = 2000

print(model<2026)
print(model<1999)


# >=	Greater than or equal to

brand = 2020

print(brand>=2020)

print(brand>=2019)

print(brand>=2026)



# <=	Less than or equal to


pop = 100
print(pop<=101)
print(pop<=99)





# Important:

# = assigns a value to a variable.  year = 2026

# == checks whether two values are equal.  print(2026==2026)







# 6 Boolean Expressions

# A Boolean expression is an expression that produces either True or False.

# For example:

# age = 26
# result = age > 18
# print(result)

# Output:
# True



# What happened here?

# * age > 18 is the comparison.
# * Python checks whether 26 is greater than 18.
# * The result is True.
# * We store that result inside the variable result.

# Remember:

# A comparison can produce a Boolean value even if you don’t create a Boolean variable yourself.




year = 2026
yearcheack = year==2026
print(yearcheack)






# 7 Python Control Flow – Operators, Decisions and Loops

# Python uses logical operators, conditional statements, and iterative statements to..
# evaluate conditions, make decisions, and repeat instructions.

# 1 Logical Operators

# Used to combine conditions or reverse a Boolean result.

# Python has three logical operators:

# * and – Both conditions must be True.
# * or – At least one condition must be True.
# * not – Reverses the Boolean result (True becomes False and vice versa).

# 2 Conditional Statements

# Used to make decisions based on whether a condition is True or False.

# Python has three main conditional keywords:

# * if – Executes a block of code when a condition is True.
# * elif – Checks another condition if the previous conditions were False.
# * else – Executes a block of code when all previous conditions were False.

# 3 Iterative Statements (Loops)

# Used to repeat a block of code multiple times.

# Python has two main types of loops:

# * for – Repeats code for each item in an iterable, such as a string, list, or range of numbers.
# * while – Repeats code as long as a condition remains True.

# 4 How They Work Together

# These concepts are connected:

# * Boolean (bool) provides the two possible values: True and False.
# * Logical operators combine conditions or reverse Boolean results.
# * Conditional statements use conditions to make decisions.
# * Iterative statements repeat instructions and can use conditions to control repetition.

# Important: These concepts are not data types. They are Python programming concepts used to control how a program executes.

# Remember:

# * Logical operators → Combine or reverse conditions.
# * Conditional statements → Make decisions.
# * Iterative statements → Repeat instructions.

# Together, they form an essential foundation of Python programming and are widely used in cybersecurity.











# 8 Logical Operators

# Logical operators allow you to combine conditions or reverse their results.

# Python has three logical operators:

# * and
# * or
# * not






# 8.1 and

# Returns True only when BOTH conditions are True.

# age = 26
# print(age > 18 and age < 30)

# Output:
# True

# Why?
# * 26 > 18 → True
# * 26 < 30 → True

# Both are True, so the result is True.
# If one condition is False, the result is False.


just1 = 100

print (just1>99 and just1<101)

print(just1>101 and just1==100)






# 8.2 or

# Returns True when AT LEAST ONE condition is True.

# age = 26
# print(age < 18 or age == 26)

# Output:
# True

# Why?
# * 26 < 18 → False
# * 26 == 26 → True

# One condition is True, so the result is True.


year = 2026
print(year>2025 or year<2050)
print(year==2026 or year<2020)
print(year>2027 or year<2028)




# 8.3 not

# Reverses a Boolean value.

# * True becomes False.
# * False becomes True.

# Example:

# is_online = True
# print(not is_online)

# Output:
# False

# Because not reverses the original value.


notdear = 100
print(not notdear==1000)
print(not notdear==100)







# 8 Boolean in Conditional Statements

# Conditional statements allow Python to make decisions based on whether a condition is True or False.

# Python has three main conditional keywords:

# * if
# * elif
# * else

# All three work together to control which instructions Python executes.




# 8.1 if

# if checks a condition.

# If the condition is True, Python executes the indented code inside the if block.

# Example:

# age = 26
# if age >= 18:
#     print("Access granted")

# Output:
# Access granted

# Why?

# * Python checks whether age >= 18.
# * The result is True because 26 is greater than 18.
# * Python executes the code inside the if block.

# Another example:

# age = 16
# if age >= 18:
#     print("Access granted")

# Output:
# No output. (Nothing appears)


# Why?

# * Python checks whether 16 is greater than or equal to 18.
# * The result is False.
# * Python skips the code inside the if block.

# Remember:

# * True → Executes the code inside if.
# * False → Skips the code inside if.


year = 2026

if year>= 1999:
    print("you are in 21 century")

age = 17
if age>= 17:
    print("you are'nt an adult")






#     8.2 else

# else executes when the previous if condition is False.

# It does not check a condition itself. It provides an alternative when the if condition is not satisfied.

# Example:

# age = 16
# if age >= 18:
#     print("Access granted")
# else:
#     print("Access denied")
# Output:
# Access denied
# Why?

# * Python checks whether age >= 18.
# * The result is False.
# * Python skips the if block.
# * Python executes the else block.

# Another example:

# age = 26
# if age >= 18:
#     print("Access granted")
# else:
#     print("Access denied")
# Output:
# Access granted
# Why?

# The if condition is True, so Python executes the if block and skips else.

# Remember:

# * if → Runs when its condition is True.
# * else → Runs when the if condition is False.
# * You can only have one else in the same conditional structure.
# * else must come last.



score = 100     # it always chnage so what matter is the number of they write in the code, the number who doesn't change.


if score>= 100:
    print("you are in")
else:
    print("you can't join becuase you have less score than 100")





# 8.3 elif

# elif means “else if”.

# It allows Python to check another condition when the previous condition was False.

# You can use multiple elif statements.

# Example:

# age = 26
# if age < 18:
#     print("Minor")
# elif age < 60:
#     print("Adult")
# else:
#     print("Senior")

# Output:
# Adult

# How does it work?

# Python checks the conditions from top to bottom.

# * First condition: age < 18 → False.
# * Second condition: age < 60 → True.
# * Python executes the second block and prints “Adult”.
# * Python skips the remaining conditions.





# Another example:

# age = 65
# if age < 18:
#     print("Minor")
# elif age < 60:
#     print("Adult")
# else:
#     print("Senior")

# Output:

# Senior



# Why?

# * First condition → False.
# * Second condition → False.
# * Python executes else because all previous conditions were False.

# Important:

# Python stops checking once it finds the first True condition.


# if condition1:
#     print("First")

# elif condition2:
#     print("Second")

# elif condition3:
#     print("Third")

# elif condition4:
#     print("Fourth")

# else:
#     print("None matched")


age = 51

if age < 18:
    print("can't join!, you are underage")
elif age >= 18:
    print("Welcome, you are an adult")   
elif age >= 50:
    print("welcone, you are half a century")
elif age == 100:
    print(" you are a century")
else:
    print("you are so old for that")

# output : Welcome, you are an adult 
# why : Because age >= 18 is already True for age 51.
# Python doesn’t look for the best matching condition.
# It executes the first condition that is True and skips everything below it.


age2 = 100

if age2<18:
    print("you are under age")
elif age2 >= 100:
    print("you are a century old ")
elif age2<= 18:
    print("you are an adult")







# 8.4 Using if, elif and else Together


# We can use if, elif and else together to check multiple conditions and make decisions.


# Note (Using a Variable to Store a Result
# You don’t always have to use print() inside an if, elif or else block.
# You can assign a value to a variable depending on which condition is True, and then use that variable later.
# Example:
# score = 85
# if score >= 90:
#     result = "Excellent"
# elif score >= 75:
#     result = "Good"
# else:
#     result = "Failed"
# print(result)

# Output:

# Good

# Why?

# * Python checks the conditions.
# * The second condition is True.
# * Python assigns "Good" to the result variable.
# * After the conditional statement finishes, print(result) displays the stored value.

# Remember:

# * result = "Good" → Stores a value in a variable.
# * print(result) → Displays the stored value.
# * You can use the variable later in your program.


temp = 6

if temp>40:
    tempcon="extremly hot"
elif temp<10:
    tempcon= "very cold"
else:
    tempcon= "normal"

print(tempcon)       









# Example:

# name = "Issa"
# score = 85
# if score >= 90:
#     result = "Excellent"
# elif score >= 75:
#     result = "Good"
# elif score >= 50:
#     result = "Passed"
# else:
#     result = "Failed"
# print(f"{name}, your result is: {result}")

# Output:

# Issa, your result is: Good

# Why?

# Python checks the conditions from top to bottom.

# * First condition: score >= 90 → False.
# * Second condition: score >= 75 → True.
# * Python assigns “Good” to the result variable.
# * Python skips the remaining conditions.
# * Finally, the print statement displays the result using an f-string.






name = "issa"
from2 ="middle east"
age = 26
degree = 30


if degree>90:
    degresult ="exlent"
elif degree> 80:
    degresult= " very good"
elif degree > 60:
    degresult = "good"
elif degree> 50:
    degruslt= "normal"
elif degree== 50:
    degresult= "you've just passed"
else:
    degresult= "you've failed"           



print(f"Hello {name}, you are from {from2}, and you're {age} old. and you result is \"{degresult}\"")






# Remember:

# * if → Checks the first condition.
# * elif → Checks another condition if the previous one was False.
# * else → Executes if all previous conditions were False.
# * Python executes only the first block whose condition is True.
# * You can use multiple elif statements, but only one if and one optional else in the same conditional structure.
# * Conditions are checked from top to bottom, so their order matters.






# some extra examples


# Here are examples using the string methods i've already studied. All of them practise if, elif, and else.


# Example 1 – Checking a username with len()

# username = "Issa123"

# if len(username) < 4:
#     print("Username is too short")
# elif len(username) < 10:
#     print("Username is acceptable")
# else:
#     print("Username is too long")

# Output:

# Username is acceptable


name = "issa"
password = "100h"

if len(password)<5:
    passre ="your password is too short"
elif len(password)<11:
    passre= "your password is acceptable"
else:
    passre = "your password is too long"      

print(f"{name}, {passre}")     









# Example 2 – Checking a password with isdigit()

# password = "12345678"
# if password.isdigit():
#     print("Password contains only digits")
# elif password.isalpha():
#     print("Password contains only letters")
# else:
#     print("Password contains letters and digits or other characters")

# Output:

# Password contains only digits


platenumber="10000l"

if platenumber.isdigit():
    result3 = "correct plate number"
elif platenumber.isalpha():
    result3 = "numberes can't contain letter"  
elif platenumber.isalnum():
    result3 ="numberes can't contain letter"

print(f"hey welcome\n{result3}")






# Example 3 – Checking a message with startswith()

# message = "Hello Python"
# if message.startswith("Hi"):
#     print("Message starts with Hi")
# elif message.startswith("Hello"):
#     print("Message starts with Hello")
# else:
#     print("Unknown greeting")

# Output:

# Message starts with Hello

# Why?

# * First condition → False.
# * Second condition → True.
# * Python prints “Message starts with Hello” and stops checking.




codemess = "my codle"

if codemess.startswith("my code"):
    print("correct member")
elif codemess.startswith("the code"):
    print("correct member2")
else:
    print("fake codes")




# Example 4 – Checking a filename with endswith()

# filename = "report.pdf"
# if filename.endswith(".txt"):
#     print("Text file")
# elif filename.endswith(".pdf"):
#     print("PDF file")
# else:
#     print("Unknown file type")

# Output:

# PDF file




filename = ".pdf"

if filename.endswith(".txt"):
    print("a text file")
elif filename.endswith(".java"):
    print("a java file")
elif filename.endswith(".py"):
    print("a python file")
else:
    print("other file")








# Example 5 – Checking letters with islower() and isupper()

# word = "PYTHON"
# if word.islower():
#     print("All letters are lowercase")
# elif word.isupper():
#     print("All letters are uppercase")
# else:
#     print("Mixed uppercase and lowercase")

# Output:

# All letters are uppercase



passcode = "HHHHhhhhh"

if passcode.isupper():
    print("FAILED : all letteres are capital")
elif passcode.islower():
    print("FAILED : all letteres are small")
else:
    print("SUCCES : passcode succssed")





# 8.5 Important Rules

# * if is required to start a conditional statement.
# * elif is optional. You can use multiple elif statements.
# * else is optional. You can use only one else.
# * else must always come last.
# * Python checks conditions from top to bottom.
# * Python executes only the first block whose condition is True.
# * Indentation is important. It tells Python which instructions belong to each block.






# 8.6 Summary

# Keyword	Purpose
# if	Checks the first condition.
# elif	Checks another condition if previous conditions were False.
# else	Executes if all previous conditions were False.

# Remember:

# * if = Check the first condition.
# * elif = Check another condition.
# * else = Everything else.

# The main idea: Conditional statements allow Python to make decisions.
# Boolean values (True and False) determine which block of code Python executes.















