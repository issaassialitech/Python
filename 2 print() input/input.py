# input

# 1 what is input()

# input() is a built-in Python function that allows a program
# to receive information from the user while the program is running.

# if i write
#input()

# What happens?
# Python waits for the user to enter something.
# The user types information using the keyboard.
# The user presses Enter.
# Python receives the information and continues running.

# Important: input() waits for the user’s response before continuing to the next instruction.

#input("Enter Your Name:")


# 2 Storing user input in variables

# we can store information received from the user inside a variable.

name = input("Enter Your Name:")
print("WELOCME",name,"TO THE COMPANY")

#Understanding the code:

# input() waits for the user to enter information.
# The user enters Issa.
# Python stores the entered information inside the name variable.
# print(name) displays the stored information.

# Important: You don’t need quotation marks around the variable name.




# 3 Static vs Dynamic Values

#A Static (Hard-Coded) Values

# Values written directly into the program by the programmer.
# Predefined before the program runs.
# Do not require user input.

name = "Issaa"
age = 26


# B Dynamic Values

# Values obtained or determined while the program runs.
# Can be received from the user using input().
# Can change depending on the information provided.



#name = input("Enter Your name:\t")
#age = input("Enter Your Age:\t")
#country = "germany"


#print("you are:\t",name,"\nyour age is:\t",age,"\nyou are from:\t",country)