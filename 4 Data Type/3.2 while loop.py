# Python Iteration (Loops) — While Loop

# 0 Overview
# 1 What Is a while Loop?
# 2 Why Do We Need while Loops?
# 3 Basic Structure of a while Loop
# 4 Understanding How a while Loop Works
# 5 Understanding the Condition
# 6 Updating Variables Inside a while Loop
# 7 Infinite Loops
# 8 Using input() with a while Loop
# 9 Controlling a while Loop * True * False* break * continue * pass
# 10 Common Errors
# 11 Summary













# 1 What Is a while Loop?

# A while loop is a programming structure that repeats a block of code as long as a specified condition remains True.

# Unlike a for loop, which iterates over items in an iterable, a while loop continues executing based on a condition.

# Example:

# number = 1
# while number <= 5:
#     print(number)
#     number += 1


# Output:
# 1
# 2
# 3
# 4
# 5

# Python continues executing the instructions while number <= 5 is True.

# A while loop keeps running WHILE the condition is True.
# It stops when the condition becomes False.

# Important terminology:
# * Condition → An expression that evaluates to True or False.
# * Loop body → The indented instructions that get repeated.
# * Iteration → One repetition of the loop.


# for example we want to type from 1 to 100. we can do..
# print(1)
# print(2)
# .....
# print(100)

# also we can use while loop

number = 1

while number <=100:
    print(number)
    number = number + 1

# and also we can say 

test = 0

while test<11:
    print(test)
    test = test + 1


test2 = 100

while test2 <1001:
    print(test2)
    test2+=100











# 2 Why Do We Need while Loops?

# Sometimes we don’t know exactly how many times we need to repeat an operation.

# We want Python to continue repeating instructions until a particular condition changes.

# For example:

# * Asking a user to enter the correct password.
# * Repeating an operation until a condition is met.
# * Monitoring a process until it finishes.
# * Counting failed login attempts.
# * Waiting for a particular event.

# Cybersecurity applications:

# While loops can be useful when developing security tools that need to 
# continue operating until a specific condition is met.

# The main idea:

# A while loop repeats instructions as long as its condition remains True.







# 3 Basic Structure of a while Loop

# The general structure is:

# while condition:
#     instruction


# * while → Starts the loop.
# * condition → Determines whether the loop should continue.
# * : → Marks the beginning of the loop body.
# * Indented instruction → Executes during every iteration.

# number = 1
# while number <= 3:
#     print(number)
#     number += 1



# 4 Understanding How a while Loop Works

# First, we create a variable:

# number = 1

# Now let’s write a while loop:

# while number <= 3:
#     print(number)
#     number += 1



# What does the whole line mean?

# while number <= 3:

# It tells Python:
# “Keep repeating the indented instructions as long as number is less than or equal to 3.”

# How does Python execute it?

# First, Python checks the condition.
# First iteration:
# number = 1
# Is 1 <= 3?
# True.

# Python executes:
# print(number)
# number += 1
# Output:
# 1
# Now number becomes 2.

# Second iteration:

# number = 2
# Is 2 <= 3?
# True.
# Python executes the instructions again.
# Output:
# 2
# Now number becomes 3.
# Third iteration:

# number = 3
# Is 3 <= 3?
# True.
# Python executes the instructions again.
# Output:
# 3

# Now number becomes 4.

# Fourth check:
# number = 4
# Is 4 <= 3?
# False.
# Python stops the loop.
# Complete output:

# 1
# 2
# 3

# Remember:

# 1 Python checks the condition.
# 2 If the condition is True, it executes the loop body.
# 3 It checks the condition again.
# 4 If the condition is False, the loop finishes.




# 5 Understanding the Condition

# The condition determines whether a while loop continues or stops.



# Example 1:

# number = 5
# while number > 0:
#     print(number)
#     number -= 1

# Output:

# 5
# 4
# 3
# 2
# 1

# The loop continues while number is greater than 0.

# Example 2:
# number = 1
# while number == 1:
#     print("Access granted")
#     number += 1
# Output:
# Access granted

# Why does it execute only once?

# First check:
# 1 == 1 → True.

# Python prints the message and increases number to 2.

# Second check:
# 2 == 1 → False.
# The loop stops.

# Important:

# The condition must be True for Python to execute the loop body.




test5 = 0 

while test5 <= 5:
    print("one more attend")
    test5 = test5 + 1

print("you have reached your limit")



num = 100

while num <= 1000:
    print("hey there")
    num = num + 100
print("you have reached your limit")



attempt = 5

while attempt>=0:
    print("try again")
    attempt = attempt -1

print("try again later, you've reache dyour daily limit")



photorecive = 1

while photorecive<= 10: # is photo recive less or equal to 10? yes
    print("add youor photos")
    photorecive = photorecive +1

print("thank you! you have rached your limits")






updating = 1

while updating<=3:
    print("you can try again")
    updating+=1
print("you have reached your limit")




attmp3 = 3
name = "issa"


while attmp3 <=0:
    print("you can try again")
    attmp3 -=1

print(f"Mr {name}, you have rechead your limit")




people = 4

while people >= 5:
    print("the elevator can lift only 4 people")










# 6 Updating Variables Inside a while Loop

# This is one of the most important concepts when learning while loops.

# Look at this example:

# number = 1
# while number <= 5:
#     print(number)
#     number += 1  or   number= number + 1





# What does this instruction do?

# number += 1

# It increases the value of number by 1.

# It is equivalent to:

# number = number + 1

# How does it work?
# * First iteration: number = 1
# * Second iteration: number = 2
# * Third iteration: number = 3
# * Fourth iteration: number = 4
# * Fifth iteration: number = 5

# After that, number becomes 6, and the condition becomes False.

# Important difference between for and while loops:

# * for loop → Python automatically moves to the next item.
# * while loop → We often need to update a variable ourselves.








# 7 Infinite Loops

# An infinite loop is a loop that continues forever because its condition never becomes False.

# Example:

# number = 1
# while number <= 5:
#     print(number)

# What is the problem?

# We forgot to increase number.

# Therefore:

# * number always remains 1.
# * 1 <= 5 is always True.
# * Python continues repeating the instruction.

# Output:

# 1
# 1
# 1
# 1
# 1
# ...

# How can we fix it?

# number = 1
# while number <= 5:
#     print(number)
#     number += 1

# Remember:

# Always make sure your while loop has a way to eventually make its condition False,
# unless you intentionally want an infinite loop.








# 8 Using input() with a while Loop

# We can use input() inside a while loop to keep asking the user for information until a specific condition is met.

# 8.1 Understanding != (Not Equal To)

# The operator != means NOT equal to.

# Examples:

# * 5 != 10 → True (They are not equal.)
# * 5 != 5 → False (They are equal.)



# 8.2 Example: Asking the User

# answer = ""
# while answer != "yes":
#     answer = input("Enter yes: ")
# print("Thank you!")

# Example execution:

# Enter yes: no
# Enter yes: hello
# Enter yes: yes
# Thank you!



# How does it work?

# 1 answer = "" → Creates an empty variable.
# 2 while answer != "yes": → Checks if the answer is NOT equal to “yes”.
# 3 input() → Asks the user to enter something.
# 4 If the user enters “no”, the condition is still True, so the loop repeats.
# 5 If the user enters “yes”, the condition becomes False, so the loop stops.
# 6 Python moves to the next line and prints “Thank you!”.





# Remember:

# * input() → Gets information from the user.
# * != → Means NOT equal to.
# * while → Repeats while the condition is True.
# * When the condition becomes False, the loop stops.


password = ""

while password!="8000900":
  password=input("please type your password")
print("thank you")



# 1 Python checks the while condition.
# 2 If True, it enters the loop.
# 3 input() asks the user for a password.
# 4 The user’s answer updates the password variable.
# 5 Python goes BACK and checks the while condition again.
# 6 If True → asks again.
# 7 If False → exits the loop and prints "Thank you!".

# The important thing:

# Python doesn’t automatically stop after receiving input. It goes back to check the condition again.



# print("hi")


# password = ""

# while password!="8000900":
#   password=input("please type your password")
# print("thank you")


# answer =""

# while answer != "yes":
#   answer



code = ""

while code!="python3":
  code=input("please type the code")
print("you are in")








# 9 Controlling a while Loop

# A while loop repeats instructions as long as its condition is True.

# Python provides different ways to control how a loop executes.

# In this section, we will learn five concepts:

# * while True → Creates a loop that repeats indefinitely.
# * while False → Creates a loop whose body never executes.
# * break → Terminates the entire loop.
# * continue → Skips the remaining instructions in the current iteration and moves to the next iteration.
# * pass → Does nothing and acts as a placeholder.

# Important distinction:

# while True and while False are Boolean values used as loop conditions.

# break, continue, and pass are statements used inside loops to control what happens during execution.









# 9.1 while True

# while True creates a loop whose condition is always True.

# Because the condition never becomes False, the loop continues repeating indefinitely unless something stops it.

# Example:

# while True:
#     print("Hello")

# Output:

# Hello
# Hello
# Hello
# Hello
# ...

# How it works:

# 1 Python checks the condition: True
# 2 Because it is True, Python executes the code inside the loop
# 3 Python returns to the condition
# 4 The condition is still True
# 5 The loop repeats again

# Important: This creates an infinite loop because nothing inside the code stops it.
# You can manually stop a running program in the terminal using Ctrl + C.






# 9.2 while False

# while False creates a loop whose condition is always False.

# Because the condition is False from the beginning, Python skips the entire loop body.

# Example:

# while False:
#     print("Hello")
# print("Finished")

# Output:
# Finished

# How it works:

# 1 Python checks the condition: False
# 2 Because it is False, Python skips the loop body
# 3 Python continues executing the code after the loop
# Important: The instructions inside while False never execute.










# 9.3 break

# break immediately terminates the entire loop, even if the loop condition is still True.

# After break executes, Python continues with the first instruction after the loop.

# Example:

# while True:
#     print("Hello")
#     break

# Output:

# Hello

# How it works:

# 1 Python checks the condition: True
# 2 Python executes print("Hello")
# 3 Python reaches break
# 4 Python immediately terminates the loop
# 5 The program continues after the loop

# Important: break stops the entire loop, not just the current iteration.


var = 1

while True:
    print(var)
    var+=1
    if var>10:
        break




# Why do we need break?

# number = 1

# while number <= 10:
#     print(number)
#     if number == 3:
#         break
#     number += 1

# in this example, we could simply write:

# number = 1

# while number <= 3:
#     print(number)
#     number += 1

# we don’t need break here.

# So why do we need break?

# Because sometimes we don’t know when we want the loop to stop until something happens.

# Imagine a password system.
# password = ""

# while True:
#     password = input("Enter password: ")

#     if password == "python123":
#         print("Correct password!")
#         break


# Let’s understand:

# 1 while True means the loop continues indefinitely.
# 2 Python asks for a password.
# 3 if checks whether the password is correct.
# 4 If it’s correct, break terminates the loop.
# 5 If it’s incorrect, Python asks again.

# The difference

# * while number <= 3 → We already know the stopping condition.
# * while True + break → We stop the loop when something happens.

# That’s the real purpose of break: to exit a loop when a particular situation occurs, 
# even if the loop’s original condition would allow it to continue.

# Task: Password Login System

# Create two variables:

# password = "python123"
# attempts = 0

# Requirements:

# 1 Ask the user to enter a password using input().
# 2 If the password is correct:
#     * Print "Access granted!"
#     * Stop the loop using break.
# 3 If the password is incorrect:
#     * Print "Wrong password!"
#     * Increase attempts by 1.
# 4 If the user makes 3 incorrect attempts:
#     * Print "Account locked!"
#     * Stop the loop using break.



password=""
attempts = 0

while True:
  password=input("please type your passwrd")
  if password =="python123":
    print("Access granted")
    break
  else:
    print("wrong password")
  attempts+=1
  if attempts == 3:
    print("Account Locked")
    break

# Task: Shopping Purchase Limit

# Create two variables:

# balance = 100
# total_spent = 0

# Use while True to create a simple shopping system.

# Requirements:

# 1 Ask the user to enter the price of an item using input().
# 2 Convert the input into an integer using int().
# 3 Add the price to total_spent.
# 4 If total_spent becomes greater than or equal to balance:
#     * Print "You have reached your spending limit!"
#     * Stop the loop using break.
# 5 Otherwise, print how much money you have spent so far.


balance = 100
total_spent = 0



while True:
  price=input("please enter the price")
  price=int(price)
  total_spent= total_spent+price
  if total_spent>=balance:
    print("you have reached your spending limit")
    break
  else:
    print(f"you have spent {price} and reamiang{balance-price}")


    # Task: Shopping Purchase Limit

# Create two variables:

# balance = 100
# total_spent = 0

# Use while True to create a simple shopping system.

# Requirements:

# 1. Ask the user to enter the price of an item using input().
# 2. Convert the input into an integer using int().
# 3. Add the price to total_spent.
# 4. If total_spent becomes greater than or equal to balance:
#     * Print "You have reached your spending limit!"
#     * Stop the loop using break.
# 5. Otherwise, print how much money you have spent so far.


balance = 100
total_spent = 0

# while True:
#   price=input("please enter the price")
#   price=int(price)
#   total_spent= total_spent+price
#   if total_spent>=balance:
#     print("you have reached your spending limit")
#     break
#   else:
#     print(f"you have spent {price} and reamiang{balance-price}")





x = 10

while x <= 15:
  print(x)
  x+=1
  if x == 13:
     break






# 9.4 continue

# continue skips the remaining instructions in the current iteration and moves directly to the next iteration.

# It does not terminate the entire loop.

# Example:

# number = 0
# while number < 5:
#     number += 1
#     if number == 3:
#         continue
#     print(number)

# Output:
# 1
# 2
# 4
# 5

# 1 Python starts with number = 0
# 2 The loop condition is True
# 3 Python increases number by 1
# 4 When number becomes 3, the if condition becomes True
# 5 Python executes continue and skips print(number) for that iteration
# 6 Python returns to the loop condition
# 7 The loop continues until the condition becomes False
# Important: continue skips the current iteration’s remaining instructions, but the loop itself continues.
# l = 10


# while l<15:
#   l+=1
#   if l ==12:
#     continue
#   print(l)








# 9.5 pass

# pass is a statement that does absolutely nothing.

# It acts as a placeholder when Python requires a statement but you don’t want to write the actual code yet.

# Example:

# while True:
#     pass

# This creates an infinite loop that repeatedly executes pass.
# There is no visible output because pass does nothing.


# number = 1
# while number <= 3:
#     pass

# This also creates an infinite loop because number never changes.

# 1 Python checks the condition
# 2 The condition is True
# 3 Python executes pass
# 4 pass does nothing
# 5 Python returns to the condition
# 6 The loop repeats

# Important: pass does not stop the loop or skip an iteration. It simply does nothing.
# 9.6 Difference Between break, continue and pass

# break

# * Terminates the entire loop immediately.

# continue

# * Skips the remaining instructions in the current iteration.
# * Moves to the next iteration.

# pass

# * Does nothing.
# * Allows the program to continue normally.

# 9.7 Difference Between All Five Concepts

# * while True → The loop condition is always True.
# * while False → The loop body never executes.
# * break → Terminates the entire loop.
# * continue → Skips the remaining instructions in the current iteration.
# * pass → Does nothing and acts as a placeholder.

# 9.8 Important Rules

# * while True can create an infinite loop.
# * while False skips the loop body.
# * break immediately terminates the loop.
# * continue skips the remaining instructions in the current iteration. It doesn't terminates the entire loop
# * pass does nothing.
# * break, continue, and pass must be used inside a loop or another valid context.
# * break and continue cannot be used outside a loop.







# 10 Common Errors

# When working with while loops, beginners often make mistakes that
# cause unexpected behavior or errors.

# Let’s examine the most common ones.

# 10.1 Forgetting to Update a Variable

# Example:

# number = 1
# while number <= 5:
#     print(number)

# What is the problem?

# We forgot to update the value of number.

# Therefore:

# * number always remains 1.
# * The condition number <= 5 always remains True.
# * The loop never stops.

# How to fix it:

# number = 1
# while number <= 5:
#     print(number)
#     number += 1

# 10.2 Using the Wrong Comparison Operator

# Example:

# number = 1
# while number == 5:
#     print(number)
#     number += 1

# What is the problem?

# The initial value of number is 1.
# Python checks:
# 1 == 5 → False
# Therefore, the loop body never executes.

# How to fix it:

# number = 1
# while number <= 5:
#     print(number)
#     number += 1

# 10.3 Incorrect Indentation

# Example:

# number = 1
# while number <= 3:
# print(number)
# number += 1

# What is the problem?

# Python expects the instructions belonging to the loop to be indented.

# How to fix it:

# number = 1
# while number <= 3:
#     print(number)
#     number += 1





# 10.4 Forgetting to Convert input()

# Example:

# age = input("Enter your age: ")
# while age < 18:
#     print("You are under 18")

# What is the problem?
# input() returns a string, not an integer.
# Python cannot directly compare a string with an integer using <.
# How to fix it:
# age = int(input("Enter your age: "))
# while age < 18:
#     print("You are under 18")
# 10.5 Creating an Unintentional Infinite Loop

# Example:

# while True:
#     password = input("Enter password: ")
#     if password == "python123":
#         print("Access granted!")

# What is the problem?

# Even when the password is correct, the loop continues because we forgot to use break.

# How to fix it:

# while True:
#     password = input("Enter password: ")
#     if password == "python123":
#         print("Access granted!")
#         break

# 10.6 Updating a Variable in the Wrong Place

# Example:

# number = 1
# while number <= 5:
#     if number == 3:
#         continue
#     print(number)
#     number += 1
# What is the problem?

# When number becomes 3, Python executes continue.
# This skips the remaining instructions, including number += 1.
# Therefore, number remains 3 forever.

# How to fix it:

# number = 1
# while number <= 5:
#     if number == 3:
#         number += 1
#         continue
#     print(number)
#     number += 1

# Remember

# * Always make sure your loop can eventually stop.
# * Check your comparison operators.
# * Indent the loop body correctly.
# * Convert input when you need a number.
# * Use break when you need to exit a loop.
# * Be careful when using continue, especially when updating variables.







# 11 Summary

# A while loop repeats a block of code as long as its condition remains True.

# Important Concepts

# while loop

# * Repeats instructions while a condition is True.
# * Stops when the condition becomes False.

# Condition

# * Determines whether the loop continues or stops.
# * Evaluates to True or False.
# Loop body

# * Contains the indented instructions that Python repeats.

# Iteration

# * One repetition of the loop.

# Variable updating

# * Changes a variable’s value during loop execution.
# * Helps the loop eventually reach its stopping condition.

# Infinite loop
# * A loop that continues indefinitely because it never reaches a stopping condition.
# input()

# * Gets information from the user.
# * Can be used inside a while loop to repeatedly request information.

# Controlling a while Loop

# while True	Creates a loop with an always-True condition.
# while False	Creates a loop whose body never executes.
# break	          Terminates the entire loop immediately.
# continue	    Skips the remaining instructions in the current iteration.
# pass	          Does nothing; acts as a placeholder.











