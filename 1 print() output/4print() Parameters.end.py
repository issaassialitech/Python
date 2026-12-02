# print parameters
# The print() function has optional parameters that control how Python displays information.
# 1 sep (Separate) , 2 end (Ending)  etc..

# 2 end
# The end parameter controls what Python displays at the end of the print() function.

# defulat new line  end="|n" new line
# By default, Python uses a newline character (\n) to end the output of the print()
print(" hi world") 
print("how are you")
# by default that end is used to end the output with a new line. the real one is..
print(" hi world", end="\n")
print("how are you", end="\n")

# no new line end=""
print("hello", end="")
print("world")

# Space instead of a new line end=" "
print(" hi world", end=" ")
print("how are you")

# Space and comma instead of a new line end=" , "
print(" hi world", end=" , ")
print("how are you")


# Hyphen -
# goal = hi, this is an-iphone. use print parameter end to add hyphen between the two print statements.
print("hi,", end=" ")
print("this is an", end="-")
print("iphone")

# end="\t" Tab

print("name", end="\t")
print("issa")


# exercise   name :     isaa    use different end parameter to make the output like this.
print("name", end=" : \t")
print("issa")



# other symbols :


print("Issa", end="\\")   # Backslash
print("Issa", end="\'")   # Single quotation mark
print("Issa", end="\"")   # Double quotation mark

