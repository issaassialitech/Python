# print parameters
# The print() function has optional parameters that control how Python displays information.
# 1 sep (Separate) , 2 end (Ending)  etc..

# 1 sep 
# The sep parameter controls what Python displays between multiple values in a print() function.
# (Multiple values means the items you put inside print() separated by commas.) print("hellow", "world", 26)
# can be multiple strings, number or other data types. by default, python uses a space to separate the values. 
# you can chnage the separator by use the ses parameter

# default comma = sep=" " (space)
print ( "hello","world") # by default that comma is used to separte the valuse with a sopace.
# comma means sep=" " (space) by default
print ( "hello","world", sep="") # no space between the values.


# no space and more space 
# no space sep =""
# for no space between valuse we chnage the deafult by removing the space between..
# the quotes in sep parameter that adeed by default
print ("hellow", "worlf", sep="")
# for more space 
print("hello","world", sep="      ")


# hyphen - sep="-"
# for hyphen between the values we can use sep="-"
print("hellow", "python", sep="-")
print("hellow", "python", sep=" - ")

# comma sep=","
# for comma between the values we can use sep="," (it removes the default space and add comma between the values)
print("hello", "world2") # it's this print("hello","world', sep=" ")
# so if we want to make the dispaly output to hellow, world2 we do..
print("hello","world2", sep=",")
print("hellow","world2", sep=" , ")

# other symbols :
print("09", "11", "2026", sep="/") # date fromat
print("14", "30", sep=":")  # Time format
print("Users", "Issa", "Documents", sep="/")  # File path
print("issa", "gmail.com", sep="@")  # Email-like format
print("192", "168", "1", "1", sep=".")  # IP address
print("user", "account", "number", sep="_")  # Underscore separator
print("Python", "Programming", sep=" --- ")  # Visual divider