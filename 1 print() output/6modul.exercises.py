# ==================================================
# PYTHON MODULE 1 — PRINTING EXERCISES
# Total: 30 Exercises
#
# Topics:
# 1 print() function
# 2 Printing strings and numbers
# 3 Escape sequences
# 4 sep parameter
# 5 end parameter
# ==================================================


# SECTION 1 — BASIC PRINTING
# ==================================================

# 1
# Print your full name, age, and country.
# Each item must appear on a separate line.

# YOUR ANSWER:

#print("issa",\n "26" , \n "kurdistan region of iraq") # the \n must be inside the string.
print("issa\n26\nkurdistan region of iraq")



# 2
# Print the following using ONE print() statement:
# Python is interesting.
# I am learning Python.
# I will become a programmer.

# YOUR ANSWER:

print("python is intresting. \ni am learning Python. \ni will become a programmer.")



# 3
# Print the following using multiple values inside print():
# Hello Issa, you are 26 years old.

# YOUR ANSWER:

print("hello issa","you are",26,"years old")



# 4
# Print the following using ONE print() statement:
# Name: Issa
# Age: 26
# Country: Kurdistan

# YOUR ANSWER:

print("name :\tissa","\nage :\t 26","\nCountry ;\t kurdistan")




# 5
# Print the numbers 10, 20, 30, 40, and 50.
# All numbers must appear on the same line, separated by spaces.

# YOUR ANSWER:

print(10,20,30,40,50)



# SECTION 2 — ESCAPE SEQUENCES
# ==================================================

# 6
# Print this file path:
# C:\Users\Issa\Documents\Python

# YOUR ANSWER:


print("C:\\Users\\Issa\\Documents\\Python")

# 7
# Print the following using \n:
# Python
# Programming
# Language

# YOUR ANSWER:
# print(''Python,\nProgramming,\nLanguage'') # wrong becuase the comma in in string it appears in the output.
print("Python\nProgramming\nLanguage")



# 8
# Print the following output using \t:
# Name:       Issa
# Age:        26
# Country:    Kurdistan

# YOUR ANSWER:

print("Name : \t Issa","\nAge : \t 26"," \nCountry : \t Kurdistan")



# 9
# Print the following sentence with double quotation marks around Python:
# I am learning "Python" programming.

# YOUR ANSWER:

print("I am learning \"Python\" programming.")


# 10
# Print the following sentence with single quotation marks around Issa:
# My name is 'Issa' and I am learning Python.

# YOUR ANSWER:

print("my name is \'Issa\' and I am learning Python")


# SECTION 3 — SEP PARAMETER
# ==================================================

# 11
# Print these three values with a hyphen between them:
# Python-Is-Amazing
# Use ONE print() statement.

# YOUR ANSWER:

print("Python","Is","Amazing",sep="-")



# 12
# Print the following date:
# 10/11/2026
# Use sep.

# YOUR ANSWER:

print("10","11","2026", sep="/")



# 13
# Print the following IP address:
# 192.168.1.1
# Use sep.

# YOUR ANSWER:

print("192","168","1","1",sep=".")



# 14
# Print the following email-like text:
# issa@gmail.com
# Use sep.

# YOUR ANSWER:

print("issa","gmail.com",sep="@")
# Python’s sep accepts only ONE separator value per print() call. 
# i can't use the @ and . in the same print() call with sep.

# 15
# Print the following output:
# Python___Programming___Practice
# Use sep and exactly three underscores between the words.

# YOUR ANSWER:

print("Python","Programming","Practice",sep="___")



# SECTION 4 — END PARAMETER
# ==================================================

# 16
# Use THREE print() statements to produce this output:
# Hello World!
# Use end.

# YOUR ANSWER:


print("Hello", end=" ")
print("World",end="")
print("!")


# 17
# Use THREE print() statements to produce this output:
# Python-Programming-Language
# Use end.

# YOUR ANSWER:

print("Python",end="-")
print("Programming",end="-")
print("Language")


# 18
# Use TWO print() statements to produce this output:
# Name: Issa
# Age: 26
# Use end.

# YOUR ANSWER:

print("Name:","\tissa", end="\n")
print("Age:","\t26")


# 19
# Use TWO print() statements to produce this output:
# Python     Is     Amazing
# Use end to create the spaces.

# YOUR ANSWER:

print("Python","\tis", end="")
print("\tAmazing")


# 20
# Use THREE print() statements to produce this output:
# 09:30:45
# Use end.

# YOUR ANSWER:
print("09", end=":")
print("30",end=":")
print("45")


# SECTION 5 — MIXED CHALLENGES
# ==================================================

# 21
# Create the following output using print(), sep, and end:
# Name: Issa
# Age: 26
# Country: Kurdistan
# You must use at least TWO print() statements.

# YOUR ANSWER:
print("name:","\tIssa")
print("age:\t26","country:\tKurdistan",sep="\n")




# 22 Python\Learning
#create the following output using each 1 escpae 2 sep 3 end


print("Python\\Learning")

print("Python","Learning", sep="\\")

print("Python", end="\\")
print("Learning")