# Python Iteration (Loops)

# 0 Overview

# 1 What Are Iterative Statements (Loops)?
# 2 Why Do We Need Loops?


# 3 Types of Loops in Python
# * for loop * while loop

# 4 Introduction to the for Loop
# * What is a for loop? * Basic structure. * How does it work?



# 5 Understanding range()
# * What is range()? * range(stop) * range(start, stop)
# * range(start, stop, step) * Counting backwards.

# 6 Understanding the Loop Variable
# * What is a loop variable? * Where does it come from?
# * How does Python update it?

# 7 Understanding the Meaning of in
# * What does in mean? * Understanding the source.
# * How Python gets items from the source.

# 8 What Can We Use With for Loops?
# * Range objects. * Lists. * Strings. * Tuples. * Dictionaries.

# 9 Original Variables vs. Loop Variables
# 10 Instructions Inside a Loop
# * Indentation. * Repeated instructions. * print() inside loops.

# 11 Practical Examples

# 12 Common Errors

# 13 Summary










# 1 What Are Iterative Statements (Loops)?

# Iterative statements, also called loops, are programming structures that allow Python to repeat a block of code 
# multiple times.

# Instead of writing the same instructions repeatedly, we can write them once and let Python repeat them automatically.

# Imagine you want Python to print “Hello” five times.

# Without a loop:

# print("Hello")
# print("Hello")
# print("Hello")
# print("Hello")
# print("Hello")

# With a loop:

# for number in range(5):
#     print("Hello")

# Output:
# Hello
# Hello
# Hello
# Hello
# Hello

# Python automatically executes the same instruction five times.
# Important terminology:

# * Loop → A structure that repeats instructions.
# * Iteration → One repetition of a loop.
# * Loop body → The indented instructions that get repeated.











# 2 Why Do We Need Loops?

# Loops are useful when we need to perform the same operation repeatedly.

# Imagine you manage a company with 1,000 employees and want to display a welcome message for every employee.

# Without loops, you would need to write 1,000 separate print() instructions.

# With loops, you can write the instruction once and let Python repeat it.



# Other examples:

# * Printing numbers from 1 to 100.
# * Checking multiple usernames.
# * Searching through files.
# * Processing network logs.
# * Checking multiple IP addresses.
# * Repeating calculations.

# Cybersecurity applications:

# Loops are particularly useful in cybersecurity because security tools often need to examine large amounts of information.



# For example:

# * Checking multiple IP addresses.
# * Analyzing network traffic records.
# * Examining authentication logs.
# * Searching through suspicious filenames.
# * Processing lists of potential indicators of compromise (IoCs).

# The main idea:

# Loops allow us to automate repetitive tasks.





# 3 Types of Loops in Python

# Python has two main types of loops:

# 3.1 for Loop

# A for loop repeats instructions for each item in an iterable.

# for number in range(3):
#     print(number)
# Output:
# 0
# 1
# 2

# Python takes each number and executes the instruction.
# 3.2 while Loop

# A while loop repeats instructions as long as a condition remains True.
# number = 1
# while number <= 3:
#     print(number)
#     number += 1

# Output:
# 1
# 2
# 3

# Python continues repeating the instructions while number <= 3 is True.
# 4 Introduction to the for Loop

# Let’s make it simpler. First, understand the two words.

# What does Iterate mean?

# Iterate = Go through items one at a time.

# For example, imagine you have three names:

# names = ["Ali", "Ahmed", "Omar"]

# Going through these names one by one means iterating through them.


# What does Iterable mean?

# Iterable = Something Python can go through one item at a time.

# Examples:

# * List → Python can go through each item.
# * String → Python can go through each character.
# * Tuple → Python can go through each item.
# * Dictionary → Python can go through its keys.
# * Range → Python can go through its numbers.





# 4.1 What Is a for Loop?


# A for loop iterates over a sequence, executing a block of code for each item.

# What Is a Sequence?

# A sequence is an ordered collection of items that Python can access one at a time.

# Common Python sequence types include:

# 1 Strings — A sequence of characters.
# name = "ALI"
# Items: A, L, I
# 2 Lists — An ordered collection of items.
# names = ["Ali", "Ahmed", "Omar"]
# Items: Ali, Ahmed, Omar

# 3 Tuples — An ordered collection of items.
# ages = (21, 23, 34)
# Items: 21, 23, 34

# 4 Range — A sequence of numbers.
# numbers = range(1, 4)
# Items: 1, 2, 3





# Example: Iterating Over a Sequence

# names = ["Ali", "Ahmed", "Omar"]
# for name in names:
#     print(name)

# Output:

# Ali
# Ahmed
# Omar

# Python takes each item from the list, one at a time, and executes print(name).


# In simple words:

# Python takes one item at a time from the source, executes the instructions, 
# and moves to the next item until there are no more items.


# Remember:

# Iterate = Go through items one at a time.
# * Iterable = Something Python can go through one item at a time.
# * Sequence = An ordered collection of items.
# * for loop = Processes those items one by one.


# 4.2 Basic Structure of a for Loop

# The general structure is:

# for variable in iterable:
#     instruction

# Let’s understand the parts:
# * for → Starts the loop.
# * variable → Receives one item at a time.
# * in → Connects the variable to the iterable.
# * iterable → Provides the items.
# * : → Marks the beginning of the loop body.
# * Indented instruction → Executes during every iteration.
# Don’t worry if some of these terms are unfamiliar. We will study each one separately.
# 4.3 How Does a for Loop Work?

# Let’s start by creating a variable containing a string:

# name = "Python"

# Our variable name contains six characters:

# P, y, t, h, o, n

# Now let’s write a for loop:

# for letter in name:
#     print(letter)


# Understanding Every Part

# Look at this line:

# for letter in name:

# Let’s understand it step by step:

# 1 for
# Tells Python to start a for loop.

# 2 letter
# This is a new variable that we create in the for loop.
# Python uses this variable to receive one character at a time from name.

# 3 in
# Connects our new variable (letter) to the original variable (name).
# It tells Python where to get the characters.

# 4 name
# This is our original variable. It contains the string "Python".









# What Does the Whole Line Mean?

# for letter in name:

# It tells Python:

# “Go through the characters in name one at a time, put each character into the new variable letter, and repeat.”

# How Does Python Execute It?

# Python takes one character from name and puts it into letter during each iteration.



# First iteration:
# letter = "P"
# print(letter)
# Output:
# P

# Second iteration:
# letter = "y"
# print(letter)
# Output:
# y

# Third iteration:
# letter = "t"
# print(letter)
# Output: t
# Fourth iteration:
# letter = "h"
# print(letter)
# Output:
# h

# Fifth iteration:
# letter = "o"
# print(letter)
# Output:
# o

# Sixth iteration:
# letter = "n"
# print(letter)
# Output: n
# After processing all six characters, the loop finishes.

# Complete Output

# P
# y
# t
# h
# o
# n






# Another Example

# Let’s try another example:

# country = "IRAQ"
# for character in country:
#     print(character)

# Here:

# * country → Original variable containing "IRAQ".
# * character → New loop variable that receives one character at a time.
# * in → Connects the new variable to the original variable.
# * for → Starts the loop.

# Python executes it like this:

# First iteration:
# character = "I"
# Second iteration:
# character = "R"
# Third iteration:
# character = "A"
# Fourth iteration:
# character = "Q"
# Output:

# I
# R
# A
# Q
# 1 for starts the loop.

# 2 character is a new variable we create in the loop.

# 3 in connects the new variable to the original variable.

# 4 country is where Python gets the characters.

# 5 Python automatically puts one character into character during each iteration.

# 6 The indented instruction executes during every iteration.

# The most important idea: for character in country means: Take each character from country,
# put it into character, and repeat until all characters have been processed.




country ="Kurdistan"

for mycountry in country:
    print(mycountry)

print(country)


usa = {1,2,3,4}

for number in usa:
    print(number)


citys = ["Sulaymaniya","Erbil","Dohuk"]

for namecity in citys:
    print(namecity)


# for loop doen't accpet int

# num = 100

# for num2 in num:
#     print(num2)      # Output : TypeError: 'int' object is not iterable









# 5 Understanding range()

# 5.1 What Is range()?

# range() is a built-in Python function that generates a sequence of numbers.
# or
# * range is the data type.
# * range() is the built-in function used to create a range object.

# We commonly use it with for loops when we want to repeat instructions a specific number of times.

# It is commonly used with for loops when we want to repeat instructions a specific number of times or work with numbers.




# Example:

# for number in range(5):
#     print(number)

# Output:

# 0
# 1
# 2
# 3
# 4




# Important:

# * range() generates a sequence of numbers.
# * It starts at 0 by default.
# * The stopping number is not included.


# numbers = range(5)
# print(type(numbers))

# Output:

# <class 'range'>


for alone in range(9):
    print(alone)





for issa in range(10):
    print("issa is the greatest")

alan= range (10)

print(type(alan))




# 5.2 The Three Forms of range()

# There are three main ways to use range().

# 5.2.1 range(stop)

# Starts at 0 and stops before the specified number.

# for number in range(5):
#     print(number)
# Output:
# 0
# 1
# 2
# 3
# 4
# Here:

# * 0 = Starting number (default).
# * 5 = Stopping number (not included).

for num in range(7):
    print(num)






# range(5) produces five numbers.

# 5.2.2 range(start, stop)

# Allows you to choose where the sequence starts and stops.

# Example:

# for number in range(1, 6):
#     print(number)

# Output:

# 1
# 2
# 3
# 4
# 5

# Here:

# * 1 = Starting number.
# * 6 = Stopping number (not included).



for sum in range(3,11):
    print(sum)






# 5.2.3 range(start, stop, step)

# Allows you to choose the starting number, stopping number, and the amount added each time.

# Example:

# for number in range(2, 11, 2):
#     print(number)

# Output:

# 2
# 4
# 6
# 8
# 10

# Here:

# * 2 = Starting number.
# * 11 = Stopping number (not included).
# * 2 = Step (increase by 2 each time).


for lon in range(3,18,3):
    print(lon)








# Counting backwards:

# for number in range(5, 0, -1):
#     print(number)

# Output:

# 5
# 4
# 3
# 2
# 1

# A negative step makes the sequence count backwards.



for lop in range(15,2,-3):
    print(lop)






# Remember:

# * range(stop) → Choose the stopping point.
# * range(start, stop) → Choose the starting and stopping points.
# * range(start, stop, step) → Choose all three.









# 5.3 How Does range() Work Inside a for Loop?

# Let’s look at this example:

# for lum in range(9):
#     print("hi there")

# What Does the Whole Line Mean?

# for lum in range(9):

# It tells Python:

# “Repeat the indented instructions 9 times. During each repetition, take the next number generated by range(9) and put it into the variable lum.”
# How Does Python Execute It?

# First, remember:

# range(9)

# Generates these numbers:

# 0, 1, 2, 3, 4, 5, 6, 7, 8

# Python takes one number at a time and puts it into lum.






# First iteration:
# lum = 0
# print("hi there")
# Output:
# hi there

# Second iteration:
# lum = 1
# print("hi there")
# Output:
# hi there

# Third iteration:
# lum = 2
# print("hi there")
# Output:
# hi there

# Fourth iteration:
# lum = 3
# print("hi there")
# Output:
# hi there

# Fifth iteration:
# lum = 4
# print("hi there")
# Output:
# hi there

# Sixth iteration:
# lum = 5
# print("hi there")
# Output:
# hi there

# Seventh iteration:
# lum = 6
# print("hi there")
# Output:
# hi there

# Eighth iteration:
# lum = 7
# print("hi there")
# Output:
# hi there

# Ninth iteration:
# lum = 8
# print("hi there")
# Output:
# hi there

# After the ninth iteration, Python has no more numbers to process, so the loop finishes.

# Complete Output

# hi there
# hi there
# hi there
# hi there
# hi there
# hi there
# hi there
# hi there
# hi there

# Another Example

# Now let’s change the instruction:

# for lum in range(5):
#     print(lum)

# What happens?

# 1 for starts the loop.
# 2 lum is a new variable created for the loop.
# 3 in connects lum to the sequence generated by range(5).
# 4. range(5) generates five numbers: 0, 1, 2, 3, 4.
# 5 Python puts one number into lum during each iteration.
# 6 print(lum) prints the current value of lum.
# 7 After all five iterations, the loop finishes.

# Output:

# 0
# 1
# 2
# 3
# 4



# The Important Difference

# Look at these two examples:

# Example 1:

# for lum in range(5):
#     print("Hello")

# Python repeats the instruction five times and prints "Hello" each time.

# Example 2:

# for lum in range(5):
#     print(lum)

# Python repeats the instruction five times and prints the current value of lum each time.

# Remember:

# * range(5) determines how many iterations happen.
# * lum receives the current number during each iteration.
# * print("Hello") prints the same text every time.
# * print(lum) prints a different number during each iteration.

# The most important idea: range() provides the numbers, the loop variable receives those numbers one at a time,
# and the indented instructions execute during every iteration.

# One thing I want you to understand: You don’t have to use the number stored in lum.
# Python still uses it to manage the iterations. That’s why print("hi there") works even though you never print lum.





for numbertest in range(11):
    print(numbertest)

for stringtest in range(11):
    print("cyber")







# 6 Understanding the Loop Variable

# 6.1 What Is a Loop Variable?

# A loop variable is an ordinary variable that receives a different item during each iteration of a loop.

# for worker in range(3):
#     print(worker)
# Output:
# 0
# 1
# 2

# Here, worker is the loop variable.

# 6.2 Where Does the Loop Variable Come From?

# Look at this example:

# for worker in range(3):
#     print(worker)

# We never created a variable called worker before writing the loop.

# So where did it come from?

# We create it ourselves when writing the for loop.



# In this example:

# for worker in range(3):

# worker is the name we chose for our loop variable.

# Python automatically assigns the numbers from range(3) to worker, one at a time.

# How does it work?

# * First iteration: worker = 0
# * Second iteration: worker = 1
# * Third iteration: worker = 2

# You do not need to create it beforehand.
# 6.3 The Loop Variable Name Is Your Choice

# The name worker is not special.

# You can choose another valid variable name.

# Example 1:

# for worker in range(3):
#     print(worker)

# Example 2:

# for number in range(3):
#     print(number)

# Example 3:

# for banana in range(3):
#     print(banana)

# All three examples work the same way.

# The variable name is your choice.

# Important:

# Python automatically assigns a new value to the loop variable during each iteration. You don’t need to update it manually in a for loop.


# 7 Understanding the Meaning of in

# 7.1 What Does in Mean?

# In a for loop, in connects the loop variable to the iterable and tells Python where to get its items.
# workers = [1, 2, 3]
# for worker in workers:
#     print(worker)

# Read this line:
# for worker in workers:
# Imagine Python saying:

# “For every item in workers, put that item into worker and repeat.”
# 7.2 Understanding the Source

# Look at the two variables:

# workers = [1, 2, 3]

# Here, workers is the original variable. It contains three numbers.

# Now:
# for worker in workers:

# Here:
# * workers → The source of the numbers.
# * in → Connects the loop variable to the source.
# * worker → Receives one number at a time.
# Let’s see what happens:

# First iteration:

# workers = [1, 2, 3]
# worker = 1

# Second iteration:
# workers = [1, 2, 3]
# worker = 2

# Third iteration:
# workers = [1, 2, 3]
# worker = 3

# Python takes one number at a time from workers and assigns it to worker.
# 7.3 Does in Mean Inside?

# Not exactly.

# The word in has different uses in Python.
# In a for loop, it connects the loop variable to the iterable.

# Example:
# for number in range(1, 4):
#     print(number)

# Python gets numbers directly from range(1, 4).


# In a for loop, in connects the loop variable to its source.








# 8 What Can We Use With for Loops?

# A for loop can iterate through different iterable objects.

# Let’s examine the most important ones.

# 8.1 Range Objects

# A range object represents a sequence of numbers.

# Example:
# for number in range(1, 6):
#     print(number)

# Output:
# 1
# 2
# 3
# 4
# 5

# Python takes one number at a time from the range object.

# 8.2 Lists

# A list stores multiple items in one variable.

# Lists use square brackets [].

# Example:
# workers = ["Ali", "Ahmed", "Omar"]
# for worker in workers:
#     print(worker)

# Output:
# Ali
# Ahmed
# Omar

# Python takes each item from the list and assigns it to worker.

# You can also use lists containing numbers:
# ages = [20, 25, 30]
# for age in ages:
#     print(age)



# 8.3 Strings

# A string contains text.

# A for loop can go through a string one character at a time.

# Example:

# name = "ALI"
# for letter in name:
#     print(letter)

# Output:
# A
# L
# I

# How does it work?

# * First iteration: letter = "A"
# * Second iteration: letter = "L"
# * Third iteration: letter = "I"

# Python processes each character individually.

# This can be useful when examining usernames, passwords, or other text.





# 8.4 Tuples

# A tuple is similar to a list because it stores multiple items.

# Tuples use parentheses ().

# Example:
# colors = ("red", "blue", "green")
# for color in colors:
#     print(color)

# Output:
# red
# blue
# green

# The main difference between lists and tuples:

# * Lists use [] and can be modified.
# * Tuples use () and cannot be modified after creation.

# Both work with for loops in the same way.

# 8.5 Dictionaries

# A dictionary stores information in key-value pairs.

# Example:
# worker = {
#     "name": "Ali",
#     "age": 26,
#     "salary": 500
# }
# You can use a for loop to go through its keys:

# for item in worker:
#     print(item)
# Output:
# name
# age
# salary

# By default, Python gives you the dictionary’s keys.

# Getting values:
# for item in worker.values():
#     print(item)
# Output:

# Ali
# 26
# 500

# Getting both keys and values:

# for key, value in worker.items():
#     print(key, value)

# Output:
# name Ali
# age 26
# salary 500

# The for loop takes one item at a time from an iterable and assigns it to the loop variable.









# 9 Original Variables vs. Loop Variables

# This is an important concept!

# Let’s start by creating a variable:

# ages = (21, 23, 34)
# We have a variable called ages.
# It contains three numbers:
# * 21
# * 23
# * 34
# Now, let’s write a for loop:
# for age in ages:
#     print(age)

# Look carefully:

# ages and age are TWO different variables.

# * ages → Original variable containing all three numbers.
# * age → Loop variable receiving one number at a time.

# Think of it this way:
# Original variable: ages = (21, 23, 34)
# Contains all three numbers.

# Loop variable: age
# Receives one number at a time.



# How does it work?

# First iteration:
# age = 21

# Second iteration:
# age = 23

# Third iteration:
# age = 34

# Python automatically assigns one number from ages to age each time.



# 9.1 What Does print(age) Do?

# print(age)

# It means: “Show me whatever value is currently inside age.”

# But look at these examples:

# print("Welcome")

# It means: Show me the word Welcome.

# print("Welcome", age)

# It means: Show me Welcome and the number currently inside age.
# Output:

# Welcome 21
# Welcome 23
# Welcome 34

# Remember:

# The loop decides what repeats. The print() instruction decides what appears on the screen.



prices =[10,20,30]

for price in prices:
    print("new price", price)








# 10 Instructions Inside a Loop

# 10.1 What Gets Repeated?

# Everything indented inside the loop body is executed during each iteration.

# for number in range(3):
#     print("Hello")
#     print(number)

# Output:
# Hello
# 0
# Hello
# 1
# Hello
# 2

# Notice that Python repeats BOTH print() instructions.












# 10.2 Understanding Indentation

# Indentation means adding spaces at the beginning of a line of code.

# Python uses indentation to identify which instructions belong inside a loop.

# Example:

# for number in range(3):
#     print(number)
#     print("Welcome")

# Both instructions are indented, so both belong to the loop.

# What happens if an instruction is not indented?

# for number in range(3):
#     print(number)
# print("Finished")

# Output:

# 0
# 1
# 2
# Finished




# Here:

# * print(number) repeats three times.
# print("Finished") executes once after the loop finishes.
# Because it isn't a part of loop

# Important:

# Indentation determines which instructions belong to the loop.




for number in range(1,51):
    print("welcome", number, "to the company")
    print("enjoy your day")









# 11 Practical Examples

# 11.1 Welcoming 50 Workers

# Imagine you’re managing a company with 50 workers.

# Each worker has a unique ID number, from 1 to 50.

# You want Python to display a welcome message for every worker.

# First, we can create a variable containing the worker numbers:

# workers = range(1, 51)

# Now let’s use a for loop:

# for worker in workers:
#     print("Welcome worker", worker)

# Output:

# Welcome worker 1
# Welcome worker 2
# Welcome worker 3
# ...
# Welcome worker 50

# We wrote the print() instruction only once, but Python executed it 50 times!

# Do we need to create a separate variable?
# No.

# We can write:

# for worker in range(1, 51):
#     print("Welcome worker", worker)

# Both methods work.

# Use range() directly when you only need the numbers for that loop.

# Create a separate variable when you want to reuse the same iterable elsewhere.


# 11.2 Processing Usernames

# Imagine you have a list of usernames and want to examine each one.

# usernames = ["issa", "admin", "ahmed", "guest"]
# for username in usernames:
#     print("Checking username:", username)

# Output:
# Checking username: issa
# Checking username: admin
# Checking username: ahmed
# Checking username: guest

# Python processes each username individually.
# 11.3 Cybersecurity Example — Examining IP Addresses

# Imagine you have a list of IP addresses from a network log.

# You want to display each IP address for examination.

# ip_addresses = [
#     "192.168.1.10",
#     "192.168.1.20",
#     "10.0.0.5"
# ]
# for ip in ip_addresses:
#     print("Examining IP:", ip)

# Output:

# Examining IP: 192.168.1.10
# Examining IP: 192.168.1.20
# Examining IP: 10.0.0.5

# This demonstrates how loops can process multiple network-related values automatically.




# a challenge

# Now modify the code to:

# 1 Create a list called ip_addresses.
# 2 Include these five IP addresses:
#     * 192.168.1.10
#     * 192.168.1.20
#     * 10.0.0.5
#     * 172.16.0.8
#     * 10.0.0.15
# 3 Use a for loop to examine every IP address.
# 4 Display Examining IP: followed by each address.


ip_adrs = ["192.168.01.10","192.168.1.20","10.0.0.5","172.16.0.08","10.0.0.15"]

for ips in ip_adrs:
    print("eroor ip adresses",ips)










# 12 Common Errors

# 12.1 Forgetting the Colon (:)

# Incorrect:
# for number in range(5)
#     print(number)
# Error:
# SyntaxError: expected ':'
# Correct:
# for number in range(5):
#     print(number)

# Remember:

# A colon (:) is required at the end of a for loop statement.
# 12.2 Incorrect Indentation

# Incorrect:

# for number in range(3):
# print(number)

# Error:

# IndentationError: expected an indented block

# Correct:
# for number in range(3):
#     print(number)
# Remember:
# Instructions inside a loop must be indented. (The tap)
# 12.3 Trying to Iterate Over an Integer

# Incorrect:

# number = 100
# for item in number:
#     print(item)

# Error: TypeError: 'int' object is not iterable

# Why?
# An integer is not iterable. Python cannot go through an integer one item at a time.



# Correct:

# for item in range(100):
#     print(item)

# Remember:

# An integer is not iterable, but range() can generate a sequence of numbers that Python can iterate through.







# 12.4 Forgetting Quotation Marks Around Strings

# Incorrect:

# ip_addresses = [192.168.1.10, 10.0.0.5]

# Error: SyntaxError

# Why?

# IP addresses are text values, not numbers.

# Correct:
# ip_addresses = ["192.168.1.10", "10.0.0.5"]
# Remember:
# Strings must be written inside quotation marks.
# 12.5 Using Different Variable Names

# Incorrect:

# workers = [1, 2, 3]
# for worker in workers:
#     print(number)

# Error:

# NameError: name 'number' is not defined

# Why?

# Our loop variable is called worker, but we are trying to print number.

# Correct:

# workers = [1, 2, 3]
# for worker in workers:
#     print(worker)

# Remember:

# Use the correct variable name when accessing its value.






# 12.6 Forgetting That range() Excludes the Stop Number

# Example:

# for number in range(1, 5):
#     print(number)

# Output:
# 1
# 2
# 3
# 4

# Why doesn’t Python print 5?

# Because the stopping number in range() is not included.
# If you want to include 5:

# for number in range(1, 6):
#     print(number)

# Output:
# 1
# 2
# 3
# 4
# 5
# Remember:
# The stop number is excluded from the sequence.



# 13 Summary

# Let’s review everything we have learned about Python iteration and for loops.

# 13.1 Iterative Statements (Loops)

# Loops are programming structures that allow Python to repeat instructions automatically.

# Important terminology:

# * Loop → A structure that repeats instructions.
# * Iteration → One repetition of a loop.
# * Loop body → The indented instructions that get repeated.

# 13.2 Types of Loops

# Python has two main types of loops:

# * for loop → Repeats instructions for each item in an iterable.
# * while loop → Repeats instructions as long as a condition remains True.

# 13.3 Iterable and Sequence

# * Iterate → Go through items one at a time.
# * Iterable → Something Python can go through one item at a time.
# * Sequence → An ordered collection of items.


# 13.4 Basic Structure of a for Loop

# for variable in iterable:
#     instruction

# * for → Starts the loop.
# * variable → Receives one item at a time.
# * in → Connects the loop variable to the iterable.
# * iterable → Provides the items.
# * : → Marks the beginning of the loop body.
# * Indented instruction → Executes during every iteration.





# 13.5 Understanding range()

# range() is a built-in Python function that generates a sequence of numbers.

# Three forms:

# * range(stop)
# * range(start, stop)
# * range(start, stop, step)

# Important:

# * Starts at 0 by default.
# * The stopping number is not included.
# * A negative step allows counting backwards.
# 13.6 Understanding the Loop Variable

# A loop variable is an ordinary variable that receives a different item during each iteration.

# Example:

# for worker in range(3):
#     print(worker)

# * worker is the loop variable.
# * We choose its name.
# * Python automatically assigns a new value during each iteration.
# * We don’t need to update it manually.

# 13.7 Understanding in

# In a for loop, in connects the loop variable to the iterable and tells Python where to get its items.

# 13.8 What Can We Use With for Loops?

# A for loop can iterate through:

# 1 Range objects.
# 2 Lists.
# 3 Strings.
# 4 Tuples.
# 5 Dictionaries.


# 13.9 Original Variables vs. Loop Variables

# * Original variable → Contains the original data.
# * Loop variable → Receives one item at a time from the original data.

# They are two different variables.

# 13.10 Instructions Inside a Loop

# * Everything indented inside the loop body executes during every iteration.
# * Indentation determines which instructions belong to the loop.
# * Instructions outside the loop execute after the loop finishes.


# 13.11 Practical Applications

# Loops allow us to automate repetitive tasks.

# Examples:

# * Processing multiple usernames.
# * Examining IP addresses.
# * Checking network logs.
# * Processing security records.
# * Repeating security checks.





# 13.12 Common Errors

# Remember to avoid:

# * Forgetting the colon (:).
# * Incorrect indentation.
# * Trying to iterate over an integer.
# * Forgetting quotation marks around strings.
# * Using incorrect variable names.
# * Forgetting that range() excludes the stop number.






# The Most Important Idea

# A for loop takes one item at a time from an iterable, assigns it to the loop variable, executes the indented instructions,
# and moves to the next item until there are no more items to process.

# Loops allow Python to automate repetitive tasks instead of requiring us to write the same instructions repeatedly.




