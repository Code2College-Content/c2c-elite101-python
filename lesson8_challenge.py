# I will be doing Challenge #4: Capital Letter Index.

'''
Description: Write a function that takes a single string as an argument and returns a list of all the indexes in the string that have capital letters.
Summary: Make a function that returns the indexes in which the string has capital letters.
Input: String (User input is allowed but not required).
Output: Integer list
Edge cases: Empty string, number string
Coding keywords needed: def, return, print, for loop, if
Coding functions needed: str.isupper()

Version 1:

def capital_indexes(string):
    uppercase_chars = []
    for i in range(len(string)):
        if string[i].isupper() == True:
            uppercase_chars.append(i)
    if len(uppercase_chars) == 0:
        return "List is empty"
    return uppercase_chars

user = input()
print(capital_indexes(user))

Version 2:

def capital_indexes(string):
    uppercase_chars = []
    for index, char in enumerate(string):
        if char.isupper():
            uppercase_chars.append(index)
    if len(uppercase_chars) == 0:
        return "List is empty"
    return uppercase_chars

user = input()
print(capital_indexes(user))

'''

from string import ascii_uppercase
def capital_indexes(str_final):
    return [i for i in range(len(str_final)) if str_final[i] in ascii_uppercase]

user = input("this is your input >>")
print(capital_indexes(user))




'''
ARRAY OF UPPERCASE = []
FUNCTION capital_indexes(STRINGVARIABLE):
    FOR CHAR IN STRINGVARIABLE:
        IF CHAR.isupper() == TRUE:
            ARRAYOFUPPERCASE.append(STRINGVARIABLE.INDEXOF(CHAR))
    IF ARRAYOFUPPERCASE.LENGTH == 0:
        RETURN "LIST IS EMPTY"
    RETURN ARRAYOFUPPERCASE = []

'''
