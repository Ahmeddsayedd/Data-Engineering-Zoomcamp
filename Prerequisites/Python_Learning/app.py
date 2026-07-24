import math
import random
import copy
from pathlib import Path
import json


# NOTE: careful from changing built-in functions by assigning them to smth, for example during this file i assigned sum = 0, so sum is not int, not a function that accept iterable anymore
# NOTE: python run line by line, so in any change in variable you need to print the variable again because it is like didn't happen, just follow the run and lines of code line by line

# Source code -> Interpreter (Compiler will take it and transform it to byte code ".pyc",
# and then python virtual machine will take it and link it to libraries and other things and execute
# it be giving the machine code) -> output.

print("Hello World, This is My first Python Code")
# This is a comment

print("My name is \"Ahmed\"")  # this is escape sequence


# Python Challenge:
print('''Your learning path: \n\t - Python Basics \n\t - Data Engineering \n\t - AI''')

print('''Your learning path: 
\t - Python Basics
\t - Data Engineering
\t - AI''')  # Triple quotes to make a multi line print statement, and no need for new line in here, it reserve the new line here


name = "Ahmed"
print("My name is: " + name)
print(name, "is learning python")

name = "Aly"
print("My name is: " + name)
print(name, "is learning python")  # pyhton execute line by line


# Python Chalenge:
name = "datawithbaraa"
print("info@"+name+".com")
print("support@"+name+".com")
print("www."+name+".com")


# input("Enter your name: ") #This is useless, you need to put it into a variable
# name = input("Enter your name: ")  # to save it inside a variable
# print("you are", name)

# Note: python automatically detect data types, and if same variable used for different data types,
# the previous one will be removed and new one will take place
# Dynamic data type: can change anytime

print(2+3)  # will give 5, int
print("2"+"3")  # will give "23" because concatenate strings

# Data types:
# 1. none
# 2. single value (int, float, str, bool) primitive types
# 3. multi value (list, dict, tuple) called collections or container

a = 10  # int
b = 3.14  # float
c = "Hello"  # str
d = 'Hi'  # str
e = "1234"  # str
f = True  # bool
g = False  # bool
h = None  # it means we don't know to which data type it belongs
i = ""  # not NONE, still string, blank
j = " "  # string, empty space


# Functions types:
# 1. Standalone function: print() type()
# 2. Methods & classes: need to prepare for it before using it, upper() replace()
# 3. Operations (Magic functions): + / < > == in or
# these functions come from Standard python library or 3rd party library or user defined functions

# Standard library: python library that alreasy in python documentation
#   A) Built in modules:
# 1. functions: len(), type(), print()
# 2. class str: upper(), replace()
# 3. class int: to_byte()
# Ex: If you have value 50, it is an int, so trying to use class str on it will not work,
#  only int and some functions that make sense to use it with (len() cannot work for example)

#   B) Math module: need to be imported
# 1. Functions: abs(), round(), floor()
# here these functions to be used need to import math module first, and can only be used with math values.

# Functions vs Methods:
# Function: independent block of code: function_name(value), ex: print('hello')
# Method: Functions belong to objects or classes: value.method_name(), ex: 'hello'.upper()

text = 'hi'
number = 10
print(type(text))
print(type(number))

print(len(text))
# print(len(number)) #Error, len cannot work for integer

print(text.upper())
# print(number.upper()),  #Error, upper cannot work for integer

# print(text.bit_length()),  #Error, bit_length cannot work for text
print(number.bit_length())


# Python Challenge:
age = 21
height = 176.8
name = "Ahmed"
student = True
Working = False


# --------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------------------------------------------------------------------------
# Chapter 2 - Working with Strings: HERE EVERYTHING IS ONLY WORKING WITH STRINGS
# String Functions Categories:
# 1. Types:
# - type()
# - str(): converts any value into string datatype

name = "Ahmed"
print(type(name))

age = 21
print(type(age))
# print("Your age is: " + age), Error: can only concatenate str (not "int") to str
print("Your age is: " + str(age))
# IMPORTANT Note that here we changed only data type on printing, no assignments so age is still 'int'
print(type(age))
age = str(age)
print(type(age))  # Now after assignments we changed the data type

# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------

# 2. Math:
# - len()
# - count()

password = "123a"
print(len(password))

if len(password) < 8:
    print("Password too short")

text = """ python is easy to learn, powerfull, and may people love python. """
print(text.count("python"))  # Case sensetive Be careful, and method not function

# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------


# 3. Transformations:
# - replace
# - 'H'+'i'
# - f{}
# - split()
# - 'ha'*2
# These last 2 for Extraction:
# - 'cat'[0]
# - 'cat'[1:3]


# REPLACE()
price = "1234,56"  # MUST BE STRING HERE FOR REPLACE TO WORK
# here (old, new), and be carefull it only works with string, cannot work with integer or float
print(price.replace(",", "."))


phone = "178-233-13"
print(phone.replace("-", ""))  # replace all - with nothing

price = "$1,242.45"
# you can make any number of replaces by adding dot at the end of last replace
print(price.replace("$", "").replace(",", ""))


# Python Cgallenge: CONVERT THIS messy phone number into number format with only digits
phone_number = "+49 (176) 123-4567"
print(phone_number.replace("+", "00").replace(" ", "").replace("(", "").replace(")",
      "").replace("-", ""))  # IMPORTANT, replaced a space with nothing

# ------------------------------------------------

# 'H'+'i' concatenate string

f_name = "Ahmed"
l_name = "Aly"
full_name = f_name + " " + l_name
print(full_name)

# IMPORTANT USE CASE
folder = "C:/Users/Ahmed/"
file = "report.csv"
full_file_path = folder + file
print(full_file_path)

# ------------------------------------------------

# f-string: formated

name = "Ahmed"
age = 21
is_student = True
print("My name is: " + name + ", I am " + str(age) +
      " years old, and student status is: " + str(is_student) + ".")
# carefull here need to change any non string variable to string in order for this print to work
print(
    f"My name is: {name}, I am {age} years old, and student status is: {is_student}.")
# using formated string no need to change variables to string, easier to print.
print(f"2 + 3 = {2+3}")  # can take expressions as well
print(f"{{this is Ahmed}}")  # escape it by doupling {{}}


# ------------------------------------------------

# Split(): separator and output will be list of strings, and separator disappear
# STILL ALSO WORK ONLY WITH STRINGS
stamp = "2026-09-20 14:30"
print(stamp.split(" "))

# Use case: separate values in CSV files:
csv_file = "1234,Ahmed,Egypt,2004,13-11,M"
print(csv_file.split(","))

# ------------------------------------------------

# Multiplier *: repeat string multiple times.

# Use case: style your logs/output:

print("="*30)

# ------------------------------------------------
# split: start with index 0, in range [start:end], start included but end is not included
# [start:] if you don't specify ending, it will take everything untill the end of the string.
# [start:end:step-size]
# EX: Hello, [0:4:2]: "Hl" skipping charchters, and be carefull end not included (IMPORTANT START FROM ZERO)
# string[index] to extract charchters by position

text = "python"

print(text[0])
print(text[-6])  # Both the same

# Use case: indexing and slicing:
date = "2026-09-20"

# Extract year:
print(date[0:4])
print(date[:4])

# Extract month:
print(date[5:7])

# Extract day: IMPORTANT
print(date[-2:])
# print(date[-1:-3])  hereee NOT TRUE, you need to specify from left to right, start from left so say from -2 and leave the end empty because if you say -1, it will not be included.


# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------


# 4. Cleaning:
#   For clean whitespace:
# - lstrip(): go to left side and remove whitespaces
# - rstrip(): go to right side and remove whitespaces
# - strip(): both sides
#   Clean cases:
# - lower()
# - upper()


text = " Engineering".lstrip()
print(text)

text = "Engineering ".rstrip()
print(text)

text = " Engineering ".strip()
print(text)

# IMPORTANT: Strip does NOT remove any spaces in the middle of the text, only before and after
text = "Data Engineering".strip()
print(text)

# Not only whitespace, strip can remove anything from before or after the text
text = "###Ahmed###".strip("#")
print(text)


# USE CASE: Detetc extra spaces, check length before and after strip() to find unwanted spaces
text = " Engineering"
print(len(text))
print(len(text.strip()))
no_of_spaces = len(text) - len(text.strip())
is_clean = len(text) == len(text.strip())
print(f"number of spaces: {no_of_spaces}")
print(f"is it clean: {is_clean}")

# ------------------------------------------------
# Clean cases:
# Use case: case conversion: all string must be in lower casr or upper case
text = "python PROGRAMMING"
print(text.lower())
print(text.upper())

# use case: clean data for searching
# to clean whitespace and lowercase for clean search and matching
search = "Email ".lower().strip()
data = " email".lower().strip()
print(search == data)

# IMPORTANT PYTHON CHALLENGE
# Python Challenge: convert this messy string into: name: maria | role: data engineer | age: 27
text = "968-Maria, ( D@t@ Engineer );; 27y "

text = text.strip().lower().replace("( ", "").replace(" )", "").replace(
    ";; ", ",").replace("@", "a").strip("y").strip("968-").split(",")
print(f"name: {text[0]} | role: {text[1].strip()} | age: {text[2]}")

# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------

# 5. Search:
# - startswith()
# - endswith()
# - find()
# 'a' in 'cat'


# (startwith() or endwith() or in "which is find anywhere") it gives output as BOOLEAN VALUE true or false...


phone = "+36-70-218-0108"
print(phone.startswith("+36"))

email = "ahmedd0alyy@gmail.com"
print(email.endswith("@gmail.com"))

# validate file name or type
file = "data_backup.csv"
print(file.endswith("csv"))

# validate email: contain @
print("@" in email)  # substring in string

# ------------------------------------------------

# find(): give you index or position that this what you are searching for start with, starting position index integer
# NOTE: find her used mainly as an assitance to make tasks more dynamic
# and help in doing other bigger jobs, find index and pass it to another task
phone_1 = "+36-70-218-0108"
phone_2 = "36-70-218-0108"
# Extract only phone number without country code
print(phone_1[4:])
print(phone_2[3:])
# annoying, to count or need to clean data, another method to find starting position by first minus
print(phone_1.find("-"))
# so here we used find as an assistance to do a bigger thing, more dynamic now instead of static
print(phone_1[phone_1.find("-")+1:])
print(phone_2[phone_2.find("-")+1:])


# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------

# 6. validation:
# - isalpha(): check if only contain letters (Alphabatic, even $ or # or similar things not acceptable) and NO numbers
# - isnumeric(): check if only contain numbers and NO letters or chars or specifc chars
# Used to prevent garbage and unwanted data
country = "USA@"
print(country.isalpha())

phone = "224825029"
# 3.19 is not accepted, float cannot work here, only integers
print(phone.isnumeric())

# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------


# --------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------------------------------------------------------------------------

# Chapter 3 - Working with Numbers:
# Numeric data: int, float, complex (Real + imaginary)

# 1. Types:
# - Type()
# - int()
# - float()
# - complex()


x = 5
y = 4.6
z = 5 + 4j
print(type(x))
print(type(y))
print(type(z))


# ------------------------------------------------
# int(), float()
x = "24"
print(type(x))
x = int(x)  # change it from string into int
print(type(x))
x = float(x)
print(type(x))
print(x)

x = 3.14
print(type(x))
x = int(x)
print(type(x))
print(x)

# ------------------------------------------------
# complex() needs two part
x = 3
y = 4
print(complex(x, y))

# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------

# 2. Math operator:
# +, -, *, /, //, %, **

print(7 // 2)  # floor division, divide and rounds down
print(7 % 2)  # leftover of dividing
print(2**3)  # power, it is like multpying 2 by itself 3 times


# 3. rounding:
# - abs()
# - round()
# these using math module import
# - ceil()
# - floor()
# - trunc()

# Measure distance: abs
print(2-10)  # will get negative
print(abs(2-10))

# Rounding numbers:
# to clean it and make it more clear, round it to make it smaller and data analysis
price = 35.3243324243

# ceil(): 1.2, 1.5,1.7,1.9 all of them goes to 2, data engineering to split data into pages or batches (to make sure you have enough resources)
# floor(): 1.2, 1.5,1.7,1.9 all of them goes to 1
# round(): less than 1.5 goes to 1, more than goes to 2; but if exactly 1.5 goes to nearest even number which is 2
print(round(price))
# need to import first, and then put math. (name of the method)
print(math.ceil(price))
print(math.floor(price))
print(math.trunc(price))  # cuts of whole decimal part WITH NO ROUNDING

# IMPORTANT
print(round(price, 2))  # this means round it and put two digits after .

print(round(2.5))  # nearest even is 2
print(round(3.5))  # nearest even is 4


# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------


# 4. Advanced Math: using math module import
# - sqrt()
# - sin()
# - cos()
# - log()


# Try by yourself


# 5. Random number generation: using random module import (import random)
# - random()
# - randomint()


print(random.random())  # return random float between 0.0 and 1.0

# return random int between 1 and 6 (start, end) both start and end included
print(random.randint(1, 6))


# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------

# 6. Validation:
# - is_integer()
# - isinstance(value,datatype)


# Use case to check data quality, before rounding maybe i need first to check if they are really a whole number
# or there is some kind of bussiness idea behind decimals that i don't want to ruin
# so u check if all of them .00, you can directly round them or change them into int without losing any data
x = 7.0
# float is considered integer if it is .000... if has fractions so not
print(x.is_integer())
x = 7.1
print(x.is_integer())


# To check if value belong to a specifc data type: isinstance(value,datatype)

x = 70
# asking if x is int, and it reply with either yes or no
print(isinstance(x, int))


# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------

# Pyhton Challenge: Generate a random number from 1 to 100, and check if it is even number

x = random.randint(1, 100)
print(f"the number is: {x}, and is even: {x%2==0}")


# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------


# --------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------------------------------------------------------------------------

# Chapter 4 - Logic & Operators:
# Control flow: logic to control how your code runs:
# - should i run this part of the code?
# - should i skip it?
# - should i repeat it?


# Control flow components:
# 1. Statement:
# If/else/elif condition
# loops: for/while
# break / continue / pass
# 2. Expressions: (Questions evaluated by Yes or No)
# values: True / false
# functions: bool(), any(), all(), isinstance()

print(True)
print(False)
print(bool(123))  # True
print(bool(0))  # False
print(bool("Hi"))  # True, not empty
print(bool())  # False
print(bool(""))  # false, still empty
print(bool(None))  # False


# any(): return True if at least one of them is True
# all(): return True if all of them are True

email = ""  # False becasue empty string
phone = "238726823"
username = ""
# Use case: Validation
# Ex: allows registeration if any field is filled

print(any([email, phone, username]))

# Ex: allow registeration if and only if all fields are filled
print(all([email, phone, username]))

# isinstance to check if value belong to specific data type
print(isinstance(123, int))

# can use methods:

print("Hello".endswith("o"))

# comparison operator: == / != / < / > /  <= / >=

print("a" < "b")  # compare strings alphabetically
print("a" == "A")  # case sensetive
print("a" == "b")  # Still False becasue compared alphabetically

print(1 < 4 < 6)  # Chain, works, start from left and go to the right, TRUE


# is age between 18 and 30
age = 20
print(18 <= age <= 30)


# Logical operator: and / or / Not

# check if system is under pressure:
cpu_usage = 70
memory_usage = 95
print(cpu_usage > 90 or memory_usage > 90)


# NOTE: AND has higher priority than "OR", unless () parenthesis included which is higher priority

print((5 == 5 or 8 < 5) and 6 < 4)
# No parenthesis, so and will be executed first
print(5 == 5 or 8 < 5 and 6 < 4)


# TASK:
logged_in = True
guest = False
banned = True
# IMPORTANT
# Becarefull about the order of execution, need first to check if logged in or guest, and then check if banned, not the reverse
print((logged_in or guest) and not banned)


# Membership: in / not in: BETWEEN strings or list

print('a' in 'Data')
print('Baraa' not in ['jack', 'duke', 'jane'])

# Task: Validate that the domain is not on banned list
domain = "gmail.com"
banned_domains = ["spam.com", "fake.org", "bot.net"]
print(domain not in banned_domains)


# identity: is / isnot - Check if two variables refer to the same object in memory

a = [1, 2, 3]
b = [1, 2, 3]
# Here will be 2 objects, each will have an id, and a pointer from each variable to that id, id of object a, if of object b

print(a == b)  # True because comparing values
print(a is b)  # false because comparing id of object in the memory, id of object a is different than id of object b
# NOTE: is here not comparing values, comparing object id in the memory

# BUT IT IS TOTALLY DIFFERENT: for simple values

# since same simple value, both point to the same id object, so both have the same id, so both == and is = True
a = 5
b = 5
print(a == b)
print(a is b)


# NOTE: if you make a variable equal another variable, both as well share the same id as well, similar to simple value
# SO, both == and is = True
x = [1, 2, 3]
y = x
print(x == y)
print(x is y)  # True as well


# Use case: validate the email address, must be filled and not empty:

email = ""
email != ""  # False, shouldnt be like this, because email can be none, which will triger True as well
# better use is/is not with None, habbit from SQL
print(email != "" and email is not None)


# Python Challenge:
# 1. Check if the username is not empty and age is greater than or equal 18:
username = ""
age = 21
print(username is not None and username != "" and age >= 18)


# 2. Check if the password is at least 8 charchter long and doesnot contain spaces
password = "Ahmed1234"
print(len(password) >= 8 and " " not in password)


# 3. Check if user email is not empty, contains '@' and ends with '.com'
email = "ssfsf@.com"
print(email is not None and email !=
      "" and "@" in email and email.endswith(".com"))

# 4. check if username is string, not none, longer than 5 chars:
username = 1214212
print(isinstance(username, str) ==
      True and username is not None and len(username) > 5)


# 5. check if user is either an admin or moderator, and either they are not banned or they have verified this email:
user = "Ahmed"
moderator = ["Ahmed", "", "", ""]
admin = ["", "", "", ""]
banned = ["Ahmed", "", "", ""]
verified = ["Ahmed", "", "", ""]
print((user in admin or user in moderator) and (
    user not in banned or user in verified))


# --------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------------------------------------------------------------------------

# Chapter 5 - Conditional Statements: Run code or not


# IF / IF ELSE / ELIF:
score = 100
if score >= 95:
    print("A")  # Indentation is important here, it show where this belongs to
    # here if i write anything it will still be inside if statement
elif score >= 80:
    print("B")
else:
    print("F")

# branching elif elif ...
score = 65
if score >= 95:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")


# Nested if: if inside the condition that is true
score = 97
sub_project = True
if score >= 95:
    if sub_project == True:
        print("A+")
    else:
        print("A")


# Connecting conditions: and / or with conditions
score = 97
sub_project = True
if score >= 95 and sub_project == True:
    print("A+")
elif score >= 95:  # cannot use normal else, because else is allowed only one time in the statement, and also be carefiul don't put indentation here, because it will be inside if statemnt this way and will show an error
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")


# independent if: each if checked separately
if score >= 95:
    print("A")
else:
    print("Nothing")

if sub_project:
    print("Project submitted")
else:
    print("Not")


# inline if: ternary operator: "A" if score >=95 else "F"
# so, that means that A will take over if score is 95 or more, and else will be F

print("A" if score >= 95 else "F")

# OR:

score = 60
grade = "A" if score >= 95 else "B" if score >= 80 else "F"
print(grade)


# Simple logic: inline-if
# Complex logic: classical-if

# ------------------------------------------------
# ------------------------------------------------

# match CASE: evaluate a value aginst multiple values, run the code of first match
# Task: convert full country names into 2 letter abbreviations:

# This will be toooo long, match case will be easier
country = "United States"
if country == "United States":
    print("US")
elif country == "Egypt":
    print("EG")
else:
    print("Unknown Country")


# Match case solution:
match country:
    case "United States":
        print("US")
    case "India":
        print("IN")
    case "Egypt":
        print("EG")
    case "Germany":
        print("GE")
    case _:  # IMPORTANT: this is the default case if no match found
        print("Unknown Country")


# Python Challenge:

# 1. validate the correctness and quality of email address:
# Must not be empty, contain '.' and '@'
# must contain exactly one '@' symbol
# must end with ".com", ".org", ".net"
# must not be longer than 254 chars
# start and end with a letter or a digit

email = "ahmed@gmail.com"
email = email.strip()  # To clean it before working on it
if (email is not None and email != ""):
    if ('.' in email and '@' in email):
        if (email.count('@') == 1):
            # Here you can use only (), don't use list []
            if (email.endswith(('.com', '.org', '.net'))):
                if (len(email) <= 254):
                    # IMPORTANT DON'T FORGET IT (isalnum())
                    if (email[0].isalnum() and email[-1].isalnum()):
                        print("Valid email")
                    else:
                        print("Email must start and end with a letter or a digit")
                else:
                    print("Email must be at most 254 Chars")
            else:
                print("Valid Email must ends with .com, .org, .net")
        else:
            print("email must contain only one '@'")
    else:
        print("Email must contain '.' and '@'")
else:
    print("Email cannot be empty or none")


# Another solution:
email = "user@example.com"

is_valid = (
    email is not None
    and email != ""
    and "." in email
    and email.count("@") == 1
    and email.endswith((".com", ".org", ".net"))
    and len(email) <= 254
    and email[0].isalnum()
    and email[-1].isalnum()
)

print(is_valid)


# NOTE: if you want to stop at first condition that returns True: if-elif-else
# NOTE: if you want all conditions to be evaluated, use independent if for each check

# ------------------------------------------------
# ------------------------------------------------

# 2. Validate the quality and correctness of passwords:
# Must not be empty
# must be at least 8 chars
# must include at least 1 uppercase letter and 1 lowercase letter
# must not be the same as email
# must start and ends with a letter or a digit


# NOTE: THIS SOLUTION using elif, we negate everything, so we look for the things that make it invalide at first and then at the end if reach, then valid
email = "ahmed@gmail.com"
password = "Ahmedpassword"

if (password is None or password == ""):
    print("Password Cannot be empty")
elif (len(password) < 8):
    print("Password cannot be less than 8 chars")
# IMPORTANT NOTE NOTE NOTE NOTE NOTE #IMPORTANT NOTE NOTE NOTE NOTE NOTE
# IMPORTANT the use of any with for here (has 1 upper and has 1 lower) after negation will negate both sides and then put or instead of And
elif (not any(c.isupper() for c in password) or not any(c.islower() for c in password)):
    print("Password must have at least one lowercase and uppercase letter")
elif (password == email):
    print("Password cannot be same as email")
elif (not password[0].isalnum() or not password[-1].isalnum()):
    print("Password must start and end with letter or a digit")
else:
    print("Valid Password")


# --------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------------------------------------------------------------------------

# Chapter 6 - Loops:
# - For loop: go through a group of items one by one and do smth for each of them

# Sequence as Tuple ():
items = (1, 2, 3, 4, 5)
for item in items:  # Cool this way, more structured and clear
    print(f"first Round: {item}")


# Sequence as list []:
items = [1, 2, 3, 4, "Hi"]  # you can do a mix, doesnt matter
for item in items:
    print(f"second Round: {item}")


# Sequence as string:
items = " python"  # Space will be considered as item and will be printed as well
for item in items:
    print(f"third Round: {item}")


# Sequence as range:
# 1. range(stop): range(5) 0,1,2,3,4: stop will not be included because start at 0
for item in range(5):
    print(f"fourth Round: {item}")

# 2. range(start,stop): range(1,5): 1,2,3,4: include start but don't include stop value
for item in range(1, 5):
    print(f"fifth Round: {item}")

# 3. range(start,stop,step):
for item in range(0, 10, 2):
    print(f"six Round: {item}")

# Sequence also can be anything that is iteratable: dictionary / file /...

# For loops real world applications:
# can be used to iterate through table or tables in order to clean them or do any action, just loop through the fields or columns

# Use case 1: go through values and aggregate data (sum / count / averaging):
scores = [80, 50, 60, 70]
sum0 = 0
for score in scores:
    sum0 += score
    print(f"Current total: {sum0}")
print(f"final total: {sum0}")


# Use case 2: transform data: cleaning data before processing
# Have leading and trailing spaces, use strip() and also deal with inconsistent casting lowercase and uppercase
files = [' Report.csv ', ' DATA.csv', 'final.TXT ']
for file in files:
    # this if you don't accept txt and need it csv
    file = file.strip().lower().replace(".txt", ".csv")
    print(f"processing {file}")

# So, this power of for loops for Data preparation


# Python Challenge 1: print the 7th times table from 1 to 10 using a for loop:

for number in range(1, 11):
    print(f"7 * {number} = {7*number}")


# Pyhton challenge 2: print left alligned pyramids of stars with 6 rows using a for loop:

columns = 1
for row in range(1, 7):
    print("*" * row)  # Important not like C/C++ complication

# Advanced for loops: break / continue / pass
# Break: immediatley ends the loop
names = ['Ahmed', 'John', '', 'Sayed']
for name in names:
    if name == '':
        print("Empty value detected")
        break
    print(f"Name: {name}")

# Continue: skip one loop cycle:
names = ['Ahmed', 'John', '', 'Sayed']
for name in names:
    if name == '':
        print("Empty value detected")
        continue  # More suitable than break, just skip it
    print(f"Name: {name}")

# Pass: placeholder where nothing happens (for now just keep going, Do nothing)
names = ['Ahmed', 'John', '', 'Sayed']
for name in names:
    if name == '':
        pass  # it is like i'm leaving it for now because i didn't decide yet what i will do, so i'm saying to myself, oh there is an action i need to do here but i didn't made it yet
    print(f"Name: {name}")

# when i know the action which will be: name = name.replace('', 'unknown'), i will delete pass statement and put this action instead


# Task 1: loop through a list of days and print only the working days, skip the weekend
days = ["Monday", "Sunday", "Wednesday",
        "Thursday", "Friday", "Tuesday", "Saturday"]
for day in days:
    if day in ["Saturday", "Sunday"]:
        continue
    print(f"day: {day}")


# Task 2: scan emails to block unsafe data from entering system
emails = [
    "data#gmail.com",
    "Ahmed@gmail.com",
    "Drop Table Users;",
    "Ali@gmail.com"
]
for email in emails:
    if ";" in email:
        print("SQL Injection detected")
        break  # no more processing to protect the system
    print(f"Processing email: {email}")


# Else in loop": runs a block of code if the loop finishes naturally (loop complete) without any interruption
for i in (1, 2, 3):
    print(i)
else:
    # Action executed when loop completes naturally (IMPORTANT NOT LIKE IF/ELSE)
    print("END")
# HERE else is different, it executed if loop complete, NOT IF LOOP NOT DONE


# NOTE: use else only when you use break statement, in order to see if break statment happened or not


items = [1, 3, 4, 7]
for item in items:
    if item % 2 == 0:
        print("Even number found")
        break
    print(item)
else:
    # now here else makes sense, it only execute if break not execute
    print("All items are odd")


# For-else use cases: search and validate data:
# Task: check for missing values in names:

names = ["Ahmed", "Tuba", "None", "Whatever"]
for name in names:
    if name is None:
        print("Found missing value")
        break
else:
    print("All names are available") # NOTE: here else is associated with for NOT WITH if (IMPORTANNNNNNT)

# Task: all files are CSV:
files = ["data1.csv", "data1.pdf", "report2.csv"]
for file in files:
    if not file.endswith(".csv"):
        print(f"file: '{file}' is not a CSV")
        break
else:
    print("All files are CSV")




# Python Challenge: check whether any filename appear more than once:

files_list = [
    "report.csv",
    "data.xlsx",
    "summary.docx",
    "report.csv",
    "data.csv"
]
for file1 in files_list:
    count = 0
    for file2 in files_list:
        if file1 == file2:
            count+=1
    if count > 1:
        print(f"file: {file1} appeared more than once")
        break
else:
    print("All files appeared only once")



# ------------------------------------------------
# ------------------------------------------------

# Nested loops: nested for loop
for x in range(3):
    for y in range(2):
        print(f"({x},{y})")

# Use case: Crossing data, Pairing data: all possiple compination of 2 lists

colors = ["red", "green", "blue"]
sizes = ["L", "M", "S"]
for color in colors:
    for size in sizes:
        print(f"{color} - Size: {size}")

# Use case 2: navigate hierachy
years = ["2026", "2027"]
Months = ["Jan", "Feb"]
days = range(1,29)
for y in years:
    for m in Months:
        for d in days:
            print(f"report_{y}_{m}_{d}.csv")

# Use case 3: Navigate through tables and columns
tables = ["customers", "orders", "product", "prices"]
columns = ["id", "create_data"]
for t in tables:
    for c in columns:
        print(f"SELECT count(*) FROM {t} where {c} is Null") # this automated querries 

# Advanced data engineers do the same to automate it and make it easier, instead of hardcoding it
# Metadata driven pipelines: write metadata (table names / columns / data types /...), and then make script to iterate through metadata and do smth
# Save alot of time



# ------------------------------------------------
# ------------------------------------------------

# While loops: repeat as long condition is true (No iterator, so no predifined sequence but risk of unknown times and infinite loop)
# Task: build a counter from 1 to 5:
counter = 1
while(counter < 6):
    print(counter)
    counter+=1 # update is important to not go for infinite loop

# write a program to keep asking do you agree? until the user types yes

#answer = ""
#while(answer.lower().strip() != "yes"):
#    answer = input("Do you agree?: (yes/no)")
#print("Thank you")



# ------------------------------------------------
# ------------------------------------------------

# While(true): infinite loop until we say break
#while True:
#    print("I'm unstoppable") 

#while True: 
#    answer = input("Do you agree?: (yes/no)")
#    if answer == "yes":
#        break
#print("Thank you")




# Python Challenge: Allow up to 3 attemps in total, if user types yes print"Glad we are on the same page", otherwise print"3 strikes you are out"

#counter = 0
#while True: 
#    answer = input("Do you agree?: (yes/no)")
#    counter +=1
#    if answer == "yes":
#        print("glad we are on the same page")
#        break
#    if counter == 3:
#        print("3 strikes, you are out")
#        break


# also you can use else together with while and condition of attempt less than 3 to achieve this answer in simplier way




# --------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------------------------------------------------------------------------

# --------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------------------------------------------------------------------------


# Chapter 7 - Data Structures: way of organizing and storing data so it can be used effictiently
# Ex: list[] / tuple() / set{} / dict{}
# Used when you have mutliple values for same topic

# List[]: most common
# tuple(): locked, so you cannot change the items inside it
# set{}: collection of items, but items must be unique
# dict{}: key: value

# Standard library: built-in modeule: 
# Functions: print() / type() / len() / sum() / max()
# <class 'list'>: append() / insert() / sort()
# <class 'tuple'>: count() / index() - CANNOT change values inside it, so no add or remove or edit
# <class 'set'>: add() / remove()
# <class 'dict'>: get() / key()

# Function vs Method:
#1. Function: syntax: function_name(variable)
costs = [10,20,30]
print(len(costs))
# Also it takes an input, do smth, and gives an output

# 2. Methods: syntax: variable.method_name()
costs = [10,20,30]
costs.remove(20)
print(costs)
#Takes an input and most of the time, it change that input itself


# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------

# List[]: ordered collection of items, changable, allow duplicates

# 1. Create list:
empty = [] #Empty list
letters = ['a','b','c'] # behind the scenes, python create 2 types of objects: 1 for the list itself, and 3 string objects for the 3 values of the list... and the list object have arrary with addresses pointing to the objects values.
# So, it is just box of pointers pointing to the objects values itself
print(empty)
print(letters)
print(type(empty))
print(type(letters))
#NOTE: You can mix data tyles inside a list: because it is just pointer pointing 3 different objects, and these objects can be different from one another
mixed = ['a', 1, True, None]
print(mixed)
print(type(mixed))


# Create list by converting 'cat' will be ['c','a','t'] or any other type will be items to the list
# adding values using list() method:
empty = list() #carefull this here is () as a method NOT []
print(empty)

# NOTE NOTE NOTE NOTE IMPORTANT
letters = list('python') #this let you get every char of this string and make an item inside a list, so it will create a list of number of items same as number of chars
print(letters)

numbers = list(range(5)) # this means go create a sequence of numbers from 0 to 4, and after that create a list out of these items.
print(numbers)




# Nested list - 2D list
# behind the scenes: list object will be pointing to 2 another objects lists, which each object list of them will be pointing to their values objects

matrix = [['a','b','c'],
          ['d','e','f']] #can be mixed as well if you want
print(matrix)
print(type(matrix))


# ------------------------------------------------
# ------------------------------------------------


# 2. Access / read from list

# A) Indexing: get one item
lst = ['a','b','c','d']
print(lst[2]) # indexing, start from 0, and you can get the last item by index -1
matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
print(matrix[2]) # will get the whole row 
print(matrix[1][2])

# first item of first row [0][0], last item of last row [-1][-1]


# B) slicing: get multiple items: need to tell start index of slicing, and stop index of slicing
# syntax: letter[1:3]: get second item (index 1) and stop at 4th item (4TH item not included)

lst = ['a','b','c','d']
print(lst[:2]) # stop at 2, start from first, no need to mention 0
print(lst[2:]) # print everything starting from 2
print(lst[:]) # nothing defined so get the whole list

print(matrix[:2]) # here because it is a atric, indexes here is for the other lists inside it, so 0: first list, 1: second list and so on
# so this will print first and second lists inside the matrix completley (stop at 3)
print(matrix[1:]) # priniting starting from second list till the end
print(matrix[2][:2]) # this means go to row number 3, and get to me first two items



# ------------------------------------------------
# ------------------------------------------------

# 3. Unpacking list: variable1, variable2, variable3,.... = list_name
# use case: the need to do some kind of transformation or aggregation to data, so u need first to separate the values from each other into different variables
person = ['Ahmed', 29, 'Data Engineer', 'Egypt']
name = person[0]
age = person[1]
role = person[2]
country = person[3]

#Smarter solution: Unpacking(list of variables separated by comma)
name, age, role, country = person #need to be in the right order because it will take the order from index 0 to the end, better than assigning directly manually


#NOTE NOTE NOTE NOTE NOTE very powerfull idea
# If you don't want to assign variable for each item, you can use * to tell python put the rest of the fields into one single list variable
name, *details, country = person # Here details contain age, role (because i'm not interested in them)

print(name)
print(details)
print(country)

#NOTE: you are allowed to use only one asterisk* in unpacking (ONLY ONE)

#Unpacking rules: number of variables must matchthe values exactly, NO MORE AND NO LESS (if you are not using asterisk*)

numbers = [1]
first, *rest = numbers
print(first)
print(rest) # aterisk collects leftovers and it is fine to be none (but only asterisk is allowed to not match)


# Unpacking using "_": for the values or items that you don't want to create a variable to them, you don't waste memory by putting "_" in their place to tell python ignore this item and don't extract it

person = ['Ahmed', 29, 'Data Engineer', 'Egypt']
name, _, role, _ = person
print(name)
print(role)


# Unpacking using "_" AND "*" both at the same time to combine both powers, i want to ignore the rest, without the need to put _ in every item

# use case: need first and last item only, or first item only or last item only
person = ['Ahmed', 29, 'Data Engineer', 'Egypt']
name, *_, country = person
print(name)
print(country)


# ------------------------------------------------
# ------------------------------------------------

# 4. Explore and analyze list:
# - max() / min()
# - sum()
# - len()
# - all() / any(): all items are true / at least on is true
# - .count(): how often
# - .index(): where it happened (FIRST APPEARENCE)
# - in: check if it exist
# - is: identity
# - == / != / ..

numbers = [1,2,3,4,5]
numbers2 = [5,4,3,2,1]
print(f"Max: {max(numbers)}")
print(f"All of them are true: {all(numbers)}")
print(f"All of them are true: {all(['a','','c'])}")
print(f"number 5 appear: {numbers.count(5)} times") # here it is a method
print(f"The index of number 4 is: {numbers.index(4)}")
print(f"is 7 member of the list: {7 in numbers}")
print(numbers < numbers2) # here python is lazy, it doesn't check all numbers, just check the first number in both list, if they are equal it move to the next element to check


list1 = [1,2,3]
list2 = [1,2,3]
print(list1 == list2) #True, same items
print(list1 is list2) #False, 2 separate objects


# ------------------------------------------------
# ------------------------------------------------

# 5. Changing list:
# A) Add items:
# .append(): append value to the end of the list

letters = ['a','b','c','d']
letters.append('e')
letters.append('f')
print(letters)

# .insert(index,value to add), here not at the end, you choose where
letters.insert(0, 'x')
print(letters)

matrix = [
    ['a','b','c'], #row 0
    ['d','e','f'], #row 1
    ['g','h','i'] #row 2
]
matrix.append(['j','k','l']) #append new row inside the matrix
matrix.insert(0, ['a','a','a']) # here always need to add list if it is nested list, so the add need to be list
matrix.append('x') #here it targeted the outer list, it made it make another object list as 4th row
matrix[1].append('y') #now i'm targeting the inner list by saying okay go to the row number 1, and append to the end the y
matrix[0].insert(0,'z') # here adding z to start of row 0
print(matrix)



# B) Removing items:

# .clear(): remove all the items (Everything)
letters = ['a','b','c','d']
letters.clear()
print(letters)


# .remove(value): remove specifc value (first match of it, first appearence)
letters = ['a','b','a']
letters.remove('a')
print(letters) # here only first 'a' removed, the second untouched because only first appearence

# .pop(index): so remove using index not value
letters = ['a','b','c', 'd']
removed = letters.pop(2) # to remove c, if just pop(), it will remove the last item
print(letters) 
print(f"removed item: {removed}")

#NOTE: remove and return the number removed from the list to you (like stack)

matrix = [
    ['a','b','c'], #row 0
    ['d','e','f'], #row 1
    ['g','h','i'] #row 2
]
matrix.remove(['a','b','c']) #specify the whole list
print(matrix)
matrix.pop() # remove last list
print(matrix)
#matrix.remove('e') #ERROR, the big outer list doesn't have 'e', it have only pointers to the other lists
matrix[0].remove('e') #BE CAREFUL here 0, consider what in the matrix now after removal, NOT THE ORIGINAL BEFORE REMOVAL
print(matrix)
matrix[0].pop(0)
print(matrix)




# C) Update data in list:
letters = ['a','b','c']
letters[0] = 'x'
# letters = 'z' "so, now it is NOT list anymore, it is just a string"
print(letters)

matrix = [
    ['a','b','c'], #row 0
    ['d','e','f'], #row 1
    ['g','h','i'] #row 2
]

matrix[2] = ['x','y','z']
print(matrix)
matrix[2][1] = 't'
print(matrix)



# ------------------------------------------------
# ------------------------------------------------

# 6. Sorting list:
letters = ['a','h','m','e','d']
letters.sort()
print(letters)
letters.sort(reverse=True) #Descending
print(letters)

matrix = [
    ['g','l','r'],
    ['n','a','d'],
    ['z','e','t'] 
] 
matrix.sort() #here it will not compare all items, it will compare firt item of the inner lists, if first item is the same, it move to the second item and so on
print(matrix)
matrix.sort(reverse=True)
print(matrix)

matrix[1].sort() # here i'm targeting the exact innder list inside to be sorted, so the entire second row  will be sorted
print(matrix)


#NOTE: this method change the order of items in the ORIGINAL LIST, so we use sorted () function instead of sort() method in order to make a new list sorted
# sorted() function vs sort() method

letters = ['a','h','m','e','d']
new_sorted_list = sorted(letters)
print(letters)
print(new_sorted_list) # here there is a temporary new list sorted, and the original list unchanged
new_sorted_list = sorted(letters, reverse=True) # Descending
print(new_sorted_list)


# ------------------------------------------------
# ------------------------------------------------

# 7. Reversing list (flip) first become the last and last become the first (reverse() method vs reversed() function)
letters = ['a','h','m','e','d']
letters.reverse()
print(letters) # not sorting, just changing positions flipping it like mirroring

# now NOT CHANGING THE ORIGINAL LIST BY USING reversed() function

letters = ['a','h','m','e','d']
new_reversed_list = reversed(letters)
print(letters)
print(new_reversed_list) #NOTE: reversed here create an iterator, not a LIST
# convert data type of new_reversed_luist from iterator into list
new_reversed_list = list(reversed(letters))
print(new_reversed_list)


# ------------------------------------------------
# ------------------------------------------------

# 8. Copying list: Multiple methods
# in Data projects, we don't work directly on orignial data itself, we make compies in order to prevent data loss 
# or mistakes during transforming data, and also to check our data after transormation by comparing it to the 
# original data

# A) Assignment= : Reference, Not extra copy, the new list is also referncing the original list itself in the memory
# Risky and Not safe
letters = ['a','h','m','e','d']
letters_copy = letters
letters.pop()
letters_copy.append('z') # because assignment is a reference, changing the copy will also change the original list itself
print(letters)
print(letters_copy)

#NOTE: since both copy and list point into the same thing in memory, changing one of them automatically change the other



# B) .copy() method: will create a new copy which is independnet from the original list (separate list in memeory)

letters = ['a','h','m','e','d']
letters_copy = letters.copy() # so now independent from the original list
letters.pop()
letters_copy.append('z') 
print(letters_copy)
# note: here even if you change the original list, the copy will not be affected because it has been copied and the connection lost now

# C) Deep copy: import copy module (copy(), deepcopy())
# safest way to create a copy
matrix = [
    ['a','b'], #row 0
    ['d','e'], #row 1
]

matrix_copy = matrix.copy()
matrix.pop()
matrix_copy[0].append('z') # we now have z in both the original and copy... BUT WHYYYYYYYYYYYYYYYYY
print(matrix)
print(matrix_copy)

# copy method is just a shallow copy
# Top level (shallow): outer list containing reference to the inner lists
# Deeper level: inner lists or the data items itself

# copy is just a shallow copy, so it change only the top level, it will make a real copy, but both of them (original and copy) pointing to the samew children
# So, any change in the deeper level, will still be visible in both copy and the original
# in shallow: top level is indepndent, but the deeper level is shared...


matrix = [
    ['a','b'], #row 0
    ['d','e'], #row 1
]

matrix_copy = copy.deepcopy(matrix) #NOTE because using copuy module
matrix.pop() # top level change
matrix_copy[0].append('z') # deeper level, both of top level and deeper level is independent now
print(matrix)
print(matrix_copy)


#NOTE: copy.copy() creqte exactly the same shallow copy as method copy AND copy.copy() more general than list.copy() so it can be used with other data structure types like tuple by importing copy module



# ------------------------------------------------
# ------------------------------------------------

# 9. Testing: Is operator: to test if they are same object in memory

original = [
    ['a','b'], #row 0
    ['d','e'], #row 1
]

# Assignment:

copy1 = original
print(f"Same object: {copy1 is original}")

# Shallow copy:
copy2 = original.copy()
print(f"Same object: {copy2 is original}") # this will be false, top level
print(f"Same object: {copy2[0] is original[0]}") # this will be true, children shared in shallow copy


# Deep copy:
copy3 = copy.deepcopy(original)
print(f"Same object: {copy3 is original}") # false, deep copy both top level and children are independent
print(f"Same object: {copy3[1] is original[1]}")

#TIP: use is operator to check if they are same object or not to check independency while working


# ------------------------------------------------
# ------------------------------------------------

# 10. Compining lists:

# A) simble combining:
letters = ['a','b','c']
numbers = [1,2,3]
comb = letters + numbers
print(comb)

print(letters * 2) # multiplying not combinig lists

# combined but in separate groups, nesting splitted (2 lists, inside one big list)

comb2 = [letters, numbers]
print(comb2)

# change the list itself by adding the second list inside it, NOT MAKING A NEW COMB LIST (.extend())

numbers.extend(letters)
print(letters) # no change
print(numbers) # stretched, added to it items from letters list




# B) combining using zip(): output will be list of tuples [(a,1),(b,2),...]
# not flat All in one list, or separated, can choose which item comes after each other

# python going to stop at the shortest list, all extra items in the long list will be neglected, becasue tuble need 2 items
# output is iterator, you can convert it to list directly

letters = ['a','b','c','d']
numbers = [1,2,3]
comb = zip(letters, numbers)
print(comb) # iterator output: <zip object at 0x000001A1E1321140>
print(list(comb)) # note 'd' here is neglected, because can't find an item to allign with it in the second list

#NOTE: You can pair list with string value at the end parameter

comb2 = zip(letters, numbers, "HI")
print(list(comb2)) # NOTE: it will also be cut to be as long as the shortest list, which is "HI" in the string value

# use case: building relationships:
ids = [101,102,103]
names = ['Ahmed','Sayed','Soliman']
print(ids + names) # doesn't make any sense

print(list(zip(ids,names)))




# ------------------------------------------------
# ------------------------------------------------

# 11. Iterators: how to iterate through list: iterators vs iterables:

# unlike lists, tubles and the other data structures which require alot of memory to store every single detail about the data all at once,
# iterator doesn't store all values at once, you keep asking it for next value and it iterate and produce the next value for u
# which is more memory effectient, but you can't get access to all data inside iterator at once, you need to keep asking
# for next value until it is done
# don't save millions of rows in memory, just process them one by one when they come to you

# we need iterator for: loop, save memory, speed and flexibilty

# Iterable Object: thing that u can loop over, like list, string values (integers / true, false are not iterables)
# Iterator Object: machine that help us to do the iteration 

letters = ['a','b','c'] # if it is number not a string, ERROR, numbers not iterable
new_list = []
for l in letters:
    new_list.append(l.upper())
    print(new_list) # use case of this iteration is transformation



# Iterators: enumerate / reversed / zip: for All iterators in here, you can loop on the iterator to clean that data or do anything you want 
#NOTE NOTE NOTE NOTE NOTE NOTE NOTE IMPORTANT IMPORTANT IMPORTANT NOTE NOTE NOTE NOTE NOTE NOTE NOTE 

# A) enumerate:
# take any iterable and give you both the value and the index:

letters = ['a','b','c']
print(enumerate(letters)) # this return iterator
print(list(enumerate(letters))) # here to see the content of the iterator, because it is enumerate, it give back index as well beside the values
print(list(enumerate(letters, start=1))) # to start from 1 not 0

for index, value in enumerate(letters): # enumerate is itertator that we can use in for loop to iterate through the values
    print(index, value) 
# Use case: if we have really long list, and bad value included, i need to know in which index that issue or bad value



# B) reversed:
letters = ['a','b','c']
print(reversed(letters))
print(list(reversed(letters)))
for l in reversed(letters):
    print(l)



# c) Zip():
letters = ['a','b','c']
numbers = [1,2,3]
print(zip(letters, numbers))
print(list(zip(letters, numbers)))
for l, n in zip(letters, numbers):
    print(l, n)
# iterating through 2 lists using zip()


# d) map(): map(function, iterable), will take your list and apply transformation that you will define for each item

letters = ['a','b','c']
print(map(str.upper, letters)) # so here it will transform each item to upper case letter using the function str.upper, and will give iterator object that u can iterate through or transform it to list to print it
print(list(map(str.upper, letters)))

numbers = ['1','2','3'] # want to change it from string to integers
print(list(map(int, numbers)))

names = [' maria ', ' john', 'ahmed ']
print(list(map(str.strip, names))) #So, here unlike casting to int, i want to use specific method which is strip that i can find it in str class to transform the data

#NOTE: Map is really powerfull if you have list of data and you want to apply quick transformation to the data using it
# or we can iterate directly to it using

for n in map(str.strip, names):
    print(n) # carefull don't print names, print the iterator itself n...



# filter() iterator: use to clean data to keep only the data that we need
# filter(function, iterable): output will be filter iterator object, which can be casted to list again...

letters = ['a','', None, False, 'b', 'c']
print(filter(None, letters)) # filter None means remove all falsy values, like 0, False, "" empty
print(list(filter(None, letters)))


letters = ['a','', None, False, 'b', 'c']
print(filter(bool, letters)) # same as None, filter out all falsy values
print(list(filter(bool, letters)))



items = ['sql','123','python','42'] #Clean it by accepting only letters
print(list(filter(str.isalpha, items)))

for i in filter(str.isalpha, items):
    print(i) # we are iterating through the iterator filter output values and printing or doing whatever we want...



# ------------------------------------------------
# ------------------------------------------------

# 12. Lambda funcition: Annonymous function - input (variable/variables):Expression 

# 1 variable
multiply = lambda x: x*2
print(multiply(4))

# 2 variables
sumvalues = lambda x, y: x + y
print(sumvalues(2,9))


# Checking: Expression can be literally anything
check = lambda i: i in "python"
print(check('z')) 




# Lambda + Map:
# with lambda we can specify exactly how we will transform our data structure:

# Task: prcies are messy strings, transform it and clean it to normal floats to do some analysis on it


prices = ['$12.57','$13.652','$87.234'] 
p = '$12.50'
print(float(p.replace('$',''))) # so i used a dummy value to get the formula i need to apply the transormation
# now we can use it in the list itself

print(list(map(lambda p: float(p.replace('$','')), prices)))

# So test first on fummy value, and then put it on lambda, then map, then list casting




# Lmabda + Filter:
# filter(function, iterable) but if you need so specific filter, you can use lambda instead of function

# Task: only see high prices, more than 100 stay on the list
prices = [120, 30, 300, 80]
print(list(filter(lambda p: p >=100, prices)))

# the logic is to start from inside out, start first with getting the lambda, and then put filter around it, then list, then print it



# NESTED LIST LOGIC
# keep only students with scores higher than 70
student = [['maria', 89],
           ['Ahmed', 97],
           ['Max', 60]]


print(student[0][1] > 70) #True
print(list(filter(lambda row: row[1]  > 70, student))) #here i want to check the row, and get the second value of the row



# PYTHON Challenge: keep only students with names starting with M:
students = [['Maria', 89],
           ['Ahmed', 97],
           ['Max', 60]]
print(list(filter(lambda row: row[0].startswith('M'), students)))






# lambda + sorted: what about define custome way in how to order our list
# sorted(data, key=lambda item: key)

#Ex:
nums = [8, 3, 5, 1]

print(sorted(nums, key=lambda x: x)) # sort ascending


#Ex: sort by absolute value:
nums = [-7, 4, -2, 1]
print(sorted(nums, key = lambda x: abs(x)))


#In nested list/Matrix:
matrix = [
    [4, 20],
    [2, 10],
    [8, 15]
]

print(sorted(matrix, key = lambda row: row[0])) # sort by key ascending

print(sorted(matrix, key = lambda row: row[1], reverse=True)) # sort by second column descending

print(sorted(matrix, key = lambda row: row[0]+row[1], reverse=True)) # sort by row sum descending

#NOTE: DON'T FORGET TO PUT: key = lambda



# ------------------------------------------------
# ------------------------------------------------

# 13. List Comprehension: 3 Blocks (COOOOOOOOOOOLEST THING IN PYTHONNNNNN)
# Data transformation - loop - filter

# Behind the scenes: python create an iterator, and then start a loop, inside this loop there is a filyter, if it pass
# the filter, it will go to data transformation, if not it will be rejected... Filter is optional in here, you can skip it


#Task: normalize the domains into standard format
domains = ['www.google.com','openai.com', 'localhost', 'WWW.DATAWITHAHMED.COM']
cleaned = [
    # Data transformation: then go to this (2)
    d.lower().replace('www.', '')
    # Loop: start with it (1)
    for d in domains
    # Filter: end with it (3)
    if '.' in d # to remove (localhost) value, if this is true, do that transformation
]
print(cleaned)

# more clean way: if you want to put it in 1 line

cleaned = [d.lower().replace('www.', '') for d in domains if '.' in d] # without any (:) IMPORTANT
print(cleaned)

#NOTE: only data filtering is optional in here, anything else in comprehension is OBLIGATORY and will give syntax error if eliminated

# Data transformation + filtering
# Only data transformation
# only filtering



# if you don't want any tranformation:
cleaned = [
    d # here append only d without anything
    for d in domains
    if '.' in d 
]
print(cleaned)


# it is EASIER to do as blocks like that, don't do it one line because it is confusing






# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------

# Data Strcutures: Ordered / Duplicates / Indexed / Mutable

mylist = [10,30,20,10]
print(mylist) #Ordered, Allow Duplicates
print(mylist[1]) #Indexed
mylist[3] = 90
print(mylist) # Mutable, Changable

#SO, IN LIST EVERYTHING ALLOWED


# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------

# Tuple(): Ordered collection that can't be changed after creating it 
# (usefull in risky scenarious and data where you need to make sure that no one will be able to change this data)
# FROZEN FOR SAFETY REASON



my_tuple = (10,30,20,10)
print(my_tuple) # ordered, python keep the order as i created it / Allow duplicates
print(my_tuple[2]) #Indexed
##### my_tuple[2] = 40 #ERROR, TUPLE IS unmutable, cannot be modified, cannot add, remove, update anything


#NOTE NOTE NOTE NOTE NOTE IMPORTANT NOTE NOTE NOTE NOTE NOTE NOTE NOTE
print(sorted(my_tuple)) #output of this function is always list, not tuple, so it is like internal casting from tuble to list in order to sort it

# USE case: protceting your data


# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------

# Sets(): UNIQUE, Duplicates not allowed - unordered collection of uniquie values

my_set = {10,30,20,10}
print(my_set) # here the output order s different than what i wrote, so unordered, python will alwsys change the order randomly
# values placed using hash function using hash value, so it is totally random the order that this values will appear in sets(), NOT BY INDEX LIKE THE OTHER DATA STRUCTURES
# UNORDERED
# SPEED, check if the value exist using hash values (trade of loosing the order by having hash values which speed up search process and finding values)

# Also doesn't allow duplicates, not get an ERROR, but python will remove duplicates by default...

# print(my_set[1]) //ERROR, NOT INDEXED,,, we don't have index value, just hash values and numbers, which cannot be used

my_set.remove(20)
print(my_set) #Mutable, allow changing... 


# ------------------------------------------------
# ------------------------------------------------

# Special Methods with Set():

a = {10,20,30,40}
a.add(50)
print(a) # will put it totally random, not append.. also you can't add a value already exist
# if you want to add multiple values at once
a.update({1,2})
a.update("Hi")
print(a) # here both H and I will be inside the set

# You can use operator as wuick shortcute:
a |= {1,2} # works like update

# to remove values:
a.remove(10) # throws an error if the value is missing (Annoying)
print(a)
# safer method to remove values:
a.discard(10) # No error if you try to remove unexisting value in here
print(a)


# Math methods in sets():

a = {10,20,30,40}
b = {30,40,50,60}

print(a.union(b)) # all items from both sets 
print(a | b) # same as union

print(a.intersection(b)) #common items between them
print(a & b) # same as intersection

print(a.difference(b)) # values in a but not in b
print(a - b) # same results
print(b - a) # items in b but not in a


# non shared values:
print(a.symmetric_difference(b)) # everything that is different between 2 sets, common will be execulded




# Set Relationships methods:

a = {10,20,30,40}
b = {30,40,50,60}


# use case: quality assurance to check that master table contain everything for example or related thing
print(a.issubset(b)) # is all items in a exist in b (true / false)
print(b.issuperset(a)) #same thing, asking if b contain all items of a


# use case: if you are splitting table or data into 2 different tables, and you want to make sure that everything is splitted correctly without any intersection or left over values or missed values that exist in both tables
print(a.isdisjoint(b)) # disjoint means they both totally separated, will be false if there is at least one common element IMPORTANT




# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------

# Dictionary - Dict() - {key: value, ...}
# let you store different type of information in key: value pairs, where key descripe what data means, and value is the real data

my_dict = {
    'a': 10,
    'b': 20,
    'c': 20,
    'a': 40
}

print(my_dict) # Ordered, preserve the same order as creation,, 
# also DON'T ALLOW DUPLICATES, and only show last appearence of the duplicate
# a= 40 will be the one to be shown, last appearence only take over the key
# Python doesn't care about duplicates of the value itslef, it allow it

# Keys are Unique
# Values allow duplicates

# print(my_dict[1]) #syntax error, NOT INDEXED - still can access individual value, but not index, but using keys instead
print(my_dict['b']) # NOT INDEXED, BUT KEYED

my_dict['c'] = 80
print(my_dict) # Mutabl, can change the values of the keys...



# DICT METHODS:

# 1. Access Dictionary: keys

user = {
    'id': 1,
    'age': 21,
    'city': "Budapest"
}

print(user["city"])
# print(user["name"]), if you try to access key that is not in the dict, will eg tan error which will break the execution of the code (UNSAFE)

print(user.get("name")) # will get None, so using get is safer than using keys directly...

print(user.get("name", "Unlnown")) # to get unknown instead of None... passing default parameter if not exist...


# 2. Check:

print("age" in user)
print("name" not in user)


# 3. View objects: to view structure of the dict, keys or values or both of them

print(user.keys())
print(user.values())
print(user.items()) # to get both keys and values... but here it give you a output a list of tuple, unlike normal printing of dict..
# which will allow you to loop, transform, building new dict, comparing... and more
print(user)


for u in user:
    print(u) # here only keys
    print(u, user[u]) # here need to call the dict and pass the item to it to get the value (ANNOYING)

# More modern way

for key, value in user.items(): # here i'm looping on the output of .items(), because it give list of tubles which is iterable
    print(key, value)


# 4. Change dict:

user["name"] = "john" # adding new key at the end
print(user)

user["age"] = 35 # updating already existing value for a key
print(user)

# More modern and clear way to update: .update() method
# adds new keys and update existing ones using another dictionary

user.update({"age": 40, "city": "paris"}) # here i'm updating in just one line using another dictionary (Carefull using ':' instead of '=')




age = user.pop("age")
print(f"removed item: {age}, and the dict is: {user}") #because pop return the value it removes...

# user.pop("salary") # will through an Error because it doesn't exist (which is unsafe and stop the execution of the code...)
#Safer Method:

salary = user.pop("salary", "Unknown") # so here i'm putting default value to be thrown if the key doesn't exist
print(f"removed item: {salary}, and the dict is: {user}")


# user.pop() # you can't leave it empty... need to provide a key
user.popitem() #this is okay, it will remove last item (key,value) pair
print(user)



# 5. Creating new dictionary:

user = {
    'id': None,
    'age': None,
    'city': None,
    'name': None
}

# if you have dictionary of values that you don't know, or all of them have the same value... there is easy elegant way to do it:

#fromkeys(): build a new dictionary where all keys gets the same default value
user = dict.fromkeys(['id','name','age','city'], None) #Easier than repeating all the keys that you have in your dataset
print(user)


# ------------------------------------------------
# ------------------------------------------------

# Real world applications:

# 1. Database or Api records stored as dictonaries where column names are keys, and row values are dictionary values


# 2. Mapping, converting technical code into friendly labels...
status_map = {
    "01": "open",
    "02": "on progress",
    "03": "done"
}

# or mapping abbreviations, like country abbreviation to the country names...


# 3. Config and Environmental data:
system_con = {
    "DB_HOST": "prod_db.company.com",
    "DB_PORT": 5342,
    "DB_USER": "AHMED"
}


# 4. ETL and pipeline settings: run parameters and how ETL will load the data


# 5. MetaData storing, to store the structure of your data:

table_metadata = {
    "table_name": "customers",
    "columns": {
        "id": {"type": "integer", "nullable":False}
    }
} # and so onnn



# ------------------------------------------------
# ------------------------------------------------
# Dictionary Comprehension you can say
# Python Dictionary Challenge: return a new dictionary keep only pairs with string values, convert values to uppercase (all in elegant way)

user = {
    "id": 1,
    "name": "John",
    "age": 30,
    "city": "Berlin"
}

# Using comprehension: Focus on here we apply expression which is k: v.upper, and then loop, and then filter by if statement
user_str = {
    k: v.upper() #Expression, if you put k: v, it will stay the same
    for k, v in user.items()    
    if isinstance(v, str) # to check datatype: isinstance
}

print(user_str)



# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------

# Choosing the right DS type:

# By default: List[]
# if special reasson: Data is protected: tuple()
# data unique: set{}, and compare multiple data sets together
# mapping: dict{}


# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------

# Chapter 8 - Functions:
# small reusable block of code that does one specific job

# Functions:
# 1. Built-in functions: come with python
# 2. Standard libraries: 
# Python standard: import library and then can start using them (math, datetime, random)
# External libraries: written by community, intall libraries, import them, and then use them (pandas, matplotlib, numby)

# User defined functions: you define them yourself...

# before writing new code, check if already exist (don't reinvent the wheel)
# check built in functions - standard libraries - check with your team - user defined functions - write it on your own


# User defined functions: 
# - Function definition: def function_name(): function body  (here it just creation without execution)
# - function call: function_name() (here just execution)

def great():
    print("Hello Ahmed")
great()


# Parameters vs Arguments:
# Parameters: names used in fucntion definition that descripe what data the function expects.
# Arguments: real values passed when function executed

# Function definition: def function_name(parameters)
# Function call: function_name(Argument)

# Behind the scenes: in function creation, function name, paramter and body saved inside the memory,
# and the parameter is just a placeholder for now, in function call, argument is passed to the memory to replace the placeholder parameter
# so, it is like variable name: parameter, and variable value: argument

# process it to make it more clean

def clean_txt(name):
    print(name.strip().lower())
name = " MaRia   "
clean_txt(name)
clean_txt(" AhMED  ") # can accept any value
# clean_txt() # ERROR need to pass 1 parameter, must match the definition

# print(name.strip().lower()) # can put this rule inside the function


# ------------------------------------------------
# ------------------------------------------------

# Parameters / Local Variables / Global Variables

# Global variable: outside the function, available to be accessed everywhere inside the program
# Local variable: created inside the function, available only inside that function

# Parameter: keep the raw value to be reused
# local variable: holds the processed version

#name: parameter / cleaned: local variable
def clean_txt(name):
    cleaned = name.strip().lower()
    print(cleaned)

#NOTE: global variable controls behaviour without changing the function
case_rule = "lower"
def clean_txt(name):
    cleaned = name.strip()
    if case_rule == "lower":
        cleaned = cleaned.lower()
    print(cleaned)



# ------------------------------------------------
# ------------------------------------------------

# Multiple parameters:

def clean_name(first_name, last_name):
    first = first_name.strip().lower()
    last = last_name.strip().lower() #NOTE: DON'T FORGET THE (), or it will throw an Error
    full_name = first + " " + last
    print(full_name)

clean_name(" MaRia   ", "  SmItH  ")


# two types / ways to send an arguments to the function: Keyword + Positioal

# Positional Argument: values passed to the function passed on their order ((like the last example, order of argument is very important) RISKY AND SCARY)
# Keyword Argument: vlaues passed to the function based on their names (SAFFFFFER)

clean_name(first_name = " MaRia   ",last_name= "  SmItH  ") # this is keyword ARGUMENT, easier to read and understand and less error probabaility to mix the arguments, BUT TAKE MORE TIME TO WRITE AND MAINTAIN

# Choosing between them depend on the number of arguments, if you have more than 3, go on with keyword argument

# Mixed Arguments: start with positional argument and then keyword arguments

# ------------------------------------------------
# ------------------------------------------------

# Default parameter: parameter that already has a value, so if you don't pass anything, python use that value automatically


def clean_name(first_name, last_name, country="n/a"): #here country is a default parameter, so can provide only 2 parameter for names and program will not crash
    first = first_name.strip().lower()
    last = last_name.strip().lower() 
    full_name = first + " " + last
    print(f"name is: {full_name}, country: {country}")

clean_name(" MaRia   ", "  SmItH  ")

#RULE: list parameters without a default value first, and then at the end list parameters with default value at the end, OR WILL THROUGH AN ERROR

# ------------------------------------------------
# ------------------------------------------------

# if we don't know how many arguments we will provide, FOR FLEXIBILITY: 
# *args: allow function to accept an unknown number of arguments (positional argument) 
# **kwargs: same but for keyword arguments

def totalsum(*args):
    print(type(args))
    print(sum(args)) #args: is class tuple, so python is collecting different values inside tuple (1,2,3), and now can use any function in this tuple, like sum()
totalsum(1,2) 
totalsum(1,2,3)

#can use any number of arguments without the need to worry and extend the parameters...


# WHEN TO USE *args: when you pass similar values, muliple strings, multiple numbers,...


# **kwargs: if you are using different values...
# Ex: create user profile: FLEXIBLE:

def create_user(**kwargs):
    print(type(kwargs)) #Dictionary: because using key: value pairs
    print(kwargs)
create_user(first_name="Mo", last_name="Salah", age=34, country="Egypt")

create_user(name="Ronaldo",
            country="Portugal") #Still fine, also use kwargs when you use keyword argument, because it will be used as keys, IMPORTANT



#NOTE: *args: positional arguments, only values, as tuple
#NOTE: **kwargs: keyword arguments, name & values, different type & information, Dictionary

# ------------------------------------------------
# ------------------------------------------------

# Return:

def clean_name(name):
    cleaned = name.strip().lower()
    return cleaned #or return None
cln_name = clean_name("  MaRiA  ") # need to be assigned to smth so i can use it later
print(cln_name)



# Multiple Returns:

def clean_name(name):
    if not name: 
        return None # function will stop here if condition is true
    else:
        cleaned = name.strip().lower()
        return cleaned 
cln_name = clean_name("") 
print(cln_name)



# OR:

def clean_name(name):
    lo_cleaned = name.strip().lower()
    up_cleaned = name.strip().upper()
    return lo_cleaned, up_cleaned 
cln_name = clean_name("  MaRiA  ") 
print(type(cln_name)) #here will be tuple, because returning multiple values at once will be joined together in a tuple
print(cln_name)
# OR: if you want to separate them
lo_name, up_name = clean_name("  MaRiA  ")
print(lo_name)
print(up_name) 



# ------------------------------------------------
# ------------------------------------------------

# Function types by purpose:

# 1. Action Functions: perorm an operation in the system instead of returning the values, side effect or changing smth outside the function
# Task: store an application log messages in a file, whenever an event occur:

def write_log(message):
    with open(r"C:\TestPython\file.log", "a") as file: # open the file safely and close it automatically when it is done
    # r: to tell python that it is string, not special meaning of \
    # a: mode of the file, append, add things to the end of the file
        file.write(message + "\n")
#write_log("App STARTED")
#write_log("User logged in")
write_log("App Stoped")



# 2. Transformation Functions: raw data goes in, gets transformaed, and return processed data
# Task: clean email adresses and split them into structured data (username, domain)

def clean_and_split_emails(email):
    cl_email = email.strip().lower()
    #ahmed@gmail.com
    username, domain = cl_email.split("@")
    return {"username": username,
            "domain": domain} #since we need to return data structure, so we will choose dictionary

print(clean_and_split_emails(" aHMED@gmail.CoM   "))




# 3. Validation Function: Return boolean (true / false)
# Task: check if password meets the minimum length of 8 charchters:

def is_valid_password(password):
    return len(password)>=8
print(is_valid_password("276128"))


# check if email has valid basic format

def is_valid_email(email):
    return "@" in email and "." in email

print(is_valid_email("ahme@gmail.com"))




# 4. Orchestrator function: controls program flow by calling other functions in the correct order:
# connect everything togther, and decide what next step or function to be executed (process / workflow)

# Project: recieve an email from the user, check if it is a valid email, if invalid, log the problem in a file, if valid clean and structure the format, and log each step of the program
#So, here it use other functions already made to just call in order to control the process what is done before and after 

def process_user_email(email):
    write_log("Application started")

    is_valid_email(email)

    if not is_valid_email(email):
        write_log(f"Invalid Email Recieved: {email}")
    else:
        clean_email = clean_and_split_emails(email)
        write_log(f"Processed Email: {clean_email}")
    write_log("Application End")



# so now the execution code is just these 2 lines

# email = input("Please Enter your email: ") # Remove this comment so you can test the execution code
process_user_email(email)



# NOTE: Write functions that are easy to read and understand
# Function Name: use snake_case forfunction names, using lowercase letters and separate them using underscore
# clear descriptive names that descripe what it really does, start with a verb, avoid abbreviations
# parameters names descipe their values, use full names, not abbreviations
# always descripe functions using Docstring, to help yourself and your teamates
# Docstring: first line inside the function to descripe it: """ Like this in here """", DON'T USE COMMENT, DOCSTRING use this as description and python will use it as documentation
# call it by help(function_name): and will give you full description of the function...
# Replace print with return to send data back to the program
# don't change parameters values directly, create local variables for any processing
# if one line calculation, skip assignement and put the whole thing as expression on the return
# use data type hints: to make function easier to understand
# (price: float, rate: float) -> float 
# "means that this input will return float" - so here it is used as hint for developers and me in the future to not use the wrong data types
# Explain args & return in Docstring: always descripe what goes in and what comes out of the function in the Docstring




# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------


# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------
# ------------------------------------------------

# Chapter 9 - Working with files in python:

# A) Reading files:

# So we  can reuse it later
def read_file(filename):
    # Open file - open(url, mode) - mode here is read
    file = open(filename, 'r') 
# So, here we are storing the return value of the open function in the file variable,and this variable is now interface in which we can use to interact with the file via different methods

    # Read the file - read() function, read the file and return a string, can pass a number, which specify the number of chars to read from the file
    content = file.read()
    print(content)

    # Close the file: VERY IMPORTANT, can lead to data corruption if stays open
    file.close()

    return


read_file('characters.txt')


# Second read method: read lines - gives a list of strings where each string is a line in that file:

def read_file2(filename):
    file = open(filename, 'r') 
    
    lines = file.readlines() # Since it is a list, we can loop through it:

    for line in lines:
        print(line)
    

    # Close the file: VERY IMPORTANT, can lead to data corruption if stays open
    file.close()

    return

read_file2('characters.txt')


#NOTE: if file doesn't exist it throw an error
# ------------------------------------------------
# ------------------------------------------------

# B) writing data to files:

charachters = ["Mario","Luigi","Peach","Yoshi","Bowser","Toad"]

def write_characters_to_file(filename):
    # Open file:
    file = open(filename, 'w') # Mode here is writing / if file doesn't exist, it create it for us 

    # Writing to the file
    for c in charachters: # Always here like that (i'm saying loop through all strings in that file and get string by string)
        file.write(c + "\n")

    #Close the file:
    file.close()

    return

write_characters_to_file('characters.txt')

# Note: write here delete all the content in the file, and then write on it, and everytime you run it, it delete again and write again...
# it reset the pointer everytime to the start of the file everytime and start again
# we are on write mode, if you try to read the file, it will throw an ERROR

#'w+' mode: can write and read from the file as well, BUT Useless and if you try to read from the file after writing to it, WILL NOT WORK, NOTHING WILL BE SHOWN
# when you open the file in W+ mode, it truncate the file and put cursor on start of the file, and then write on the file and cursor now is at the end of the file,
# if you try now to read from the file, the cursor is already at the end of the file and will not read anything
# can solve it by putting (file.seek(0,0)) which change the cursor position to the start of the file

# Ex:
charachters = ["Mario","Luigi","Peach","Yoshi","Bowser","Toad"]

def write_characters_to_file2(filename):
    # Open file:
    file = open(filename, 'w+') # Mode here is writing + reading but need to reset cursor position after writing

    # Writing to the file
    for c in charachters: # Always here like that (i'm saying loop through all strings in that file and get string by string)
        file.write(c + "\n")

    # Reseting cursor position:
    file.seek(0,0)

    # Reading from the file:
    content = file.read()
    print(content)

    #Close the file:
    file.close()

    return

write_characters_to_file2('characters.txt')




# ------------------------------------------------
# ------------------------------------------------

# C) Appending to  the file (writing at the end of the file without truncating the whole file)

charachters2 = ["Diddy kong","Donkey kong","Wario"]

def write_characters_to_file2(filename):
    # Open file:
    file = open(filename, 'a') # Mode here is appending, same here you can use a+ to append and read from the file, but also you will not to reset the cursor to the start of the file same as w+

    # Writing to the file
    for c in charachters2: 
        file.write(c + "\n")

    #Close the file:
    file.close()

    return

write_characters_to_file2('characters.txt')



# ------------------------------------------------
# ------------------------------------------------

# D) Working with files: finding absolute path using pathlib module (from pathlib import Path) with capital P in path

def create_path():
    # variable to hold absolute path of this python script file 
    script_dir = Path(__file__).parent # construct a new path object, and pass it special file variable in some format, which gets the full absolute path of this python file, but .parent here is used because i don't want to get the file name in the pass, just want the directory name
    #print(script_dir).parent # this give us the absolute path to this python file, and after adding .parent, it will store the parent path, not the file path itself, becasue i don't want the file name to appear at the end of the path
    #print(script_dir.parent) # now absolute path to the parent directory of this file

    path = script_dir / 'characters' # here i wanted to append the folder charchters to the path, 
    #print(path)

    path.mkdir(parents=True, exist_ok=True) # method to make a new directory or a new folder using that path
    # first argument means, if there is any missing parent directories in the way to charchters directory it will create them
    # second argument means, don't throw error if folder already exist and we are trying to recreate it
    return 

create_path()




# ------------------------------------------------
# ------------------------------------------------

# E) Pathlib to Read And Write:


file = open('characters.txt')

def create_path2():
    # Directory path:
    script_dir = Path(__file__).parent 

    # file/folder path:
    path = script_dir / 'characters' 

    #making the directory:
    path.mkdir(parents=True, exist_ok=True) 

    # update path variable to be file path, not just a directory
    path  = path / 'zelda.txt' #doesn't yet exist, but python will create it for us in write mode

    file = path.open('r') # instead of normal open(path), when we create a path variable, we got access to open file directly from the path variable itself

    #file.write("Gallon") - was in write mode in here, and then replaced with append mode to write smth after gallon
    #file.write("\nLink") - now append, this - after that we will read
    content = file.read()
    print(content)

    file.close() #IMPORTANT IN EVERY FILE

    #path.write_text("Epona") # NO need to open the file, directly can do that but it will truncate the file first and then write to it
    #content = path.read_text() #same thing without opening the file...

    return 

create_path2() # Don't forget to call



# ------------------------------------------------
# ------------------------------------------------

# F) Handling file errors:

def open_file():
    path = Path(__file__).parent
    path = path / 'does' / 'not' / 'exist.txt'

    try:
        path.open('r') #if you try to read from file that doesn't exist will throw an Error, but if you try to write, it will create the file for you first and then write...
        content = file.read()
        print(content)
        file.close()
    except FileNotFoundError: 
        print(f"{path} doesn't Exist")
    except Exception as e: #catch all errors, any other error that is not FILE NOT FOUND ERROR
        print(f"Unexpected Error: {e}")
    print("End of Functin")
    return 

open_file()


# ------------------------------------------------
# ------------------------------------------------

# G) Context Managers: auto closes file, without manual closing it

def open_file2():
    path = Path(__file__).parent / 'characters.txt'
    data = ["Mario","Luigi","Peach","Yoshi","Bowser"]

    #open(path, 'w')
    #path.open('w')

    #Context Manager way:
    with path.open('w') as file:
        for c in data:
            file.write(c+'\n') # it autmoatically close the file, no need to close it

    return

open_file2()


# ------------------------------------------------
# ------------------------------------------------

# H) Working woth JSON files: NOTE: Need to import JSON first

path = Path(__file__).parent /'characters.json'

characters = {
    "characters": [
        {"name": "Mario", "age": 25},
        {"name": "Luigi", "age": 23},
        {"name": "Peach", "age": 26},
        {"name": "Bowser", "age": 35}
    ]
}

def write_json():
    with path.open('w') as file:
        json.dump(characters, file, indent=3) # first argument is data, second is file, third is how many spaces when file created
        # json.dump serialize the json string, and write these json strings to this file...
    return

write_json()
def read_json():
    with path.open('r') as file:
        data = json.load(file) # load or read, and automatically pass it as Dictionary to work with it in python

    return data

data = read_json()
print(data)




