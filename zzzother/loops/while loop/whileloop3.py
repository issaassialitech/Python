# Example: Print numbers from 1 to 100 using one print()

numbers = 1

while numbers <= 100:
    print(numbers)
    numbers = numbers + 1


# How does it work?

# 1 Initialize the variable
# numbers = 1
# We create a variable and give it the starting value of 1.

# 2 Check the condition
# 1 <= 100 is True, so Python enters the loop.

# 3 Print the current value
# print(numbers)
# Python prints 1.

# 4 Update the variable
# numbers = numbers + 1
# Python adds 1 to the existing value.
# 1 becomes 2. No new variable is created.

# 5 Repeat
# Python checks the condition again and repeats the process.
# It continues until numbers becomes 101.
# 101 <= 100 is False, so the loop stops.


# Remember:
# Condition -> Decides whether the loop runs.
# Print     -> Displays the current value.
# Update    -> Changes the variable's value.
# Python executes instructions from top to bottom.