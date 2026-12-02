
# PYTHON print() FUNCTION — SUMMARY


# 1 WHAT IS print()?
# print() is a built-in Python function used to display output.


# A PRINTING STRINGS (TEXT)
# Strings must be inside single or double quotation marks.
# Example: print("Hello World")
# Example: print('Hello World')


# B PRINTING NUMBERS
# Numbers do not need quotation marks.
# Integer: print(25)
# Float: print(12.7)

# IMPORTANT:
# print("25") = String (text), NOT a number.
# print(25)   = Integer (number).


# C PRINTING MULTIPLE VALUES
# Use commas to separate multiple values inside print().
# Python separates them with a space by default.
# Example: print("Hello World", 25)


# D PRINTING VARIABLES
# Use the variable name WITHOUT quotation marks.
# Example:
# name = "Issa"
# age = 26
# print(name, age)


# E PRINTING CALCULATIONS
# Python performs calculations before displaying the result.
# + = Addition
# - = Subtraction
# * = Multiplication
# / = Division



# 2 ESCAPE SEQUENCES


# Escape sequences are special combinations of characters
# that begin with a backslash (\).
# They perform specific actions or display special characters.

# \n = New line
# \t = Horizontal tab
# \\ = Displays an actual backslash (\)
# \' = Displays a single quotation mark (')
# \" = Displays a double quotation mark (")

# IMPORTANT:
# Escape sequences are written INSIDE strings.
# They control how characters are displayed.



# 3 PRINT PARAMETERS


# Parameters are optional settings inside print().
# They control how Python displays the output.

# Two important parameters:
# sep = Separator
# end = Ending


# A sep (SEPARATOR)
# Controls what Python displays BETWEEN multiple values
# inside ONE print() function.

# Default: sep=" " (one space)

# sep="-"   = Hyphen between values.
# sep=""    = Nothing between values.
# sep=", "  = Comma and space between values.
# sep="\n"  = New line between values.
# sep="\t"  = Tab between values.


# B end (ENDING)
# Controls what Python displays AT THE END of each print() function.

# Default: end="\n" (new line)

# end=""   = Nothing at the end.
# end=" "  = Space at the end.
# end="-"  = Hyphen at the end.
# end="\t" = Tab at the end.
# end="\n" = New line at the end.



# 4 ESCAPE SEQUENCES vs PARAMETERS


# DO NOT CONFUSE THEM!

# ESCAPE SEQUENCES:
# Special characters that perform actions inside strings.
# Examples: \n, \t, \\

# PARAMETERS:
# Settings that control the print() function.
# Examples: sep and end.


# WHY DO sep AND end USE ESCAPE SEQUENCES?

# Because sep and end accept STRING values.
# We can put escape sequences inside those strings.

# Example:
# print("Hello", "World", sep="\n")

# BREAKDOWN:
# print() = Function.
# sep     = Parameter.
# "\n"    = String containing an escape sequence.
# \n      = The escape sequence itself.



# 5 WHAT DOES "" MEAN?


# "" represents an EMPTY STRING.
# It contains ZERO characters.

# sep="" = Nothing between values.
# end="" = Nothing at the end.

# IMPORTANT:
# "" is NOT an escape sequence.
# It simply represents an empty string.


# COMPARISON:

# sep=""   = Nothing between values.
# sep=" "  = One ordinary space between values.
# sep="\n" = New line between values.
# sep="\t" = Tab between values.

# The same rules apply to end.



# FINAL REMINDER


# print()       = Displays output.
# Strings       = Text inside quotation marks.
# Numbers       = Integers and floats.
# Variables     = Store values that can be printed.
# Calculations  = Python calculates and displays results.
# Escape        = Special characters such as \n and \t.
# sep           = Controls what goes BETWEEN values.
# end           = Controls what goes AT THE END.
# ""            = Empty string (nothing).


# REMEMBER:
# 1 sep and end are PARAMETERS.
# 2 \n and \t are ESCAPE SEQUENCES.
# 3 "" is an EMPTY STRING, not an escape sequence.