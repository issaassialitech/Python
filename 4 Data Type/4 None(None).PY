# # Python Data Types — None

# # 0 Overview
# # 1 What Is None?
# # 2 Understanding NoneType
# # 3 Why Do We Need None?
# # 4 Checking for None
# # 5 Difference Between None, 0, False and “”
# # 6 Using None in Python Programs
# # 7 Common Errors
# # 8 Using None with for and while Loops
# # 9 Summary





# # 1 What Is None?

# # None is a special Python value that represents the absence of a value.

# # It means that a variable currently has no meaningful value assigned to it.

# # Example:

# # result = None
# # print(result)

# # Output:

# # None

# # Here, the variable result exists, but it currently holds no actual value.

# # Important:

# # None does not mean zero, False, or an empty string. It represents the absence of a value.








# # 2 Understanding NoneType

# # NoneType is the data type of the special value None.

# # We can check its data type using type().

# # result = None
# # print(type(result))

# # Output:
# # <class 'NoneType'>

# # Important terminology:

# # * None → The special value.
# # * NoneType → The data type of None.
# # 3 Why Do We Need None?

# # Sometimes we need to create a variable before we have an actual value to assign to it.

# # We can use None to represent that the value is currently unavailable or has not been provided yet.

# # Example:

# # password = None
# # password = input("Enter your password: ")
# # print(password)

# # Initially, password contains None.

# # After the user enters a password, the variable stores the entered string instead.

# # Another example:

# # user = None
# # if user is None:
# #     print("No user is currently logged in.")

# # Output:

# # No user is currently logged in.




# # 4 Checking for None

# # Python provides two operators that we can use to check whether a value is None.

# # * is
# # * is not

# # 4.1 Using is

# # The is operator checks whether a value is the special value None.

# # Example:

# # result = None
# # if result is None:
# #     print("No result available.")

# # Output:

# # No result available.

# # How does it work?

# # 1 Python checks whether result is None.
# # 2 The condition is True.
# # 3 Python executes the indented instruction.
# # 4 It prints “No result available.”



# # 4.2 Using is not

# # The is not operator checks whether a value is not None.
# # result = 100
# # if result is not None:
# #     print("A result is available.")

# # Output:
# # A result is available.

# # How does it work?
# # 1 Python checks whether result is not None.
# # 2 The condition is True because result contains 100.
# # 3 Python executes the indented instruction.
# # Important:
# # Use is None and is not None when checking for None.
# # 5 Difference Between None, 0, False and “”

# # These values are different, even though they can all behave as False in a Boolean context.

# # Let’s examine them:

# # * None → Represents the absence of a value.
# # * 0 → Represents the number zero.
# # * False → Represents a Boolean false value.
# # * "" → Represents an empty string.

# # a = None
# # b = 0
# # c = False
# # d = ""
# # print(type(a))
# # print(type(b))
# # print(type(c))
# # print(type(d))

# # Output:

# # <class 'NoneType'>
# # <class 'int'>
# # <class 'bool'>
# # <class 'str'>

# # Important:
# # Although these values can all behave as False in conditions,
# they are not the same value and do not have the same data type.



# # 6 Using None in Python Programs

# # Let’s examine a practical example.

# # Imagine a login system where no user is logged in initially.

# # logged_in_user = None

# # username = input("Enter your username: ")
# # logged_in_user = username
# # if logged_in_user is not None:
# #     print(f"Welcome, {logged_in_user}!")




# # Example execution:

# # Enter your username: Issa
# # Welcome, Issa!

# # How does it work?

# # 1 logged_in_user = None means no user is currently logged in.
# # 2 input() asks the user to enter a username.
# # 3 The entered username is assigned to logged_in_user.
# # 4 Python checks whether logged_in_user is not None.
# # 5 The condition is True.
# # 6 Python prints the welcome message.



# # 7 Common Errors

# # When working with None, beginners sometimes make mistakes.

# # Let’s examine some common ones.

# # 7.1 Writing none Instead of None

# # Incorrect:

# # result = none

# # What is the problem?

# # Python is case-sensitive, meaning uppercase and lowercase letters are different.

# # none is not the special Python value.

# # Correct:

# # result = None

# # 7.2 Confusing None with an Empty String

# # Example:

# # result = ""
# # if result is None:
# #     print("No result available.")

# # What is the problem?

# # An empty string and None are different values.

# # * "" → Empty string.
# # * None → Absence of a value.

# # Therefore, the condition is False, and Python does not print anything.

# # 7.3 Using == Instead of is

# # Example:

# # result = None
# # if result == None:
# #     print("No result available.")

# # This code works, but the recommended way to check for None is:

# # result = None
# # if result is None:
# #     print("No result available.")

# # Remember:

# # Use is None and is not None when checking for None.

# # 8 Using None with for and while Loops

# # We can use None with loops to represent missing values, unavailable information,
# or values that haven’t been assigned yet.

# # Let’s examine how it works with both types of loops.

# # 8.1 Using None with a for Loop

# # Imagine we have a list of users, but some users don’t have an age recorded.




# # Example:

# # ages = [20, None, 25, None, 30]
# # for age in ages:
# #     if age is None:
# #         print("Age is unavailable.")
# #     else:
# #         print(age)

# # Output:

# # 20
# # Age is unavailable.
# # 25
# # Age is unavailable.
# # 30
# # How does it work?

# # 1 ages contains five values, including two None values.
# # 2 The for loop iterates over each value.
# # 3 Python assigns the current value to the variable age.
# # 4 if age is None checks whether the current value is None.
# # 5 If True, Python prints “Age is unavailable.”
# # 6 Otherwise, Python prints the age.
# # 7 The loop continues until all values have been processed.

# # Important:

# # None allows us to represent missing information inside a collection.


# # 8.2 Using None with a while Loop

# # Imagine we want a user to enter their age, but we don’t want to assign a value to the variable
# until they enter a valid integer.

# # We can initialize the variable with None.


# # age = None
# # while age is None:
# #     user_input = input("Enter your age: ")
# #     if user_input.isdigit():
# #         age = int(user_input)
# #     else:
# #         print("Invalid input! Enter numbers only.")
# # print(f"Your age is {age}")
# # Example execution:

# # Enter your age: hello
# # Invalid input! Enter numbers only.
# # Enter your age: 25.5
# # Invalid input! Enter numbers only.
# # Enter your age: 25
# # Your age is 25

# # How does it work?

# # 1 age = None → Initially, age has no assigned value.

# # 2 while age is None: → Python checks whether age is None.

# # 3 Because age is None, the condition is True, and Python enters the loop.

# # 4 input() asks the user to enter their age.

# # 5 isdigit() checks whether the input contains only digits.

# # 6 If the input is valid, int() converts it into an integer and assigns it to age.

# # 7 Python returns to the while condition.

# # 8 If age now contains an integer, the condition becomes False.

# # 9 The loop stops, and Python executes the instruction after the loop.
# # Important:

# # Here, None acts as an initial value indicating that we haven’t received a valid age yet.

# # Remember

# # * None with a for loop → Helps identify missing values while iterating over a collection.
# # * None with a while loop → Can represent a value that hasn’t been received or assigned yet.
# # * is None → Checks whether a variable contains None.
# # * is not None → Checks whether a variable contains something other than None.


















# # 9 Summary

# # None is a special Python value that represents the absence of a value.

# # Important Concepts

# # None

# # * Represents the absence of a value.
# # * Is written with a capital N.

# # NoneType

# # * The data type of None.
# # * Can be checked using type().

# # is

# # * Checks whether a value is None.

# # is not

# # * Checks whether a value is not None.

# # Important Differences

# # * None → Absence of a value.
# # * 0 → Integer zero.
# # * False → Boolean false.
# # * “” → Empty string.

# # Using None with Loops

# # for loop

# # * Helps identify missing values while iterating over a collection.

# # while loop

# # * Can use None as an initial value until a valid value is assigned.

# # Key Takeaway

# # None is useful when a variable has no value yet, when information is unavailable,
# or when we need to represent the absence of a result.

# # We can also use None with for and while loops to identify missing values
# or determine whether a variable has received a valid value.