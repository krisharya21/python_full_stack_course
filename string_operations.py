# we are performing string operation topic - slicing
'''name = "Hello, World"
print(name[4:8:12])'''

# Next string operation - fstring
'''name = "sam willsan"
age = 24
print(f"my name is {name} and i am {age} years old . I am learning python")'''

# escape sequence in string->
# \n - new/ next line
# \t - tab
# \\ - backslash
# \ ' - insert a single quote inside a single quoted string
'''s1 = ("hello , i am learning python. \n how are you ?")
s2 = ("hello, \t world")
s3 = ("and \\or")
s4 = ('I am learning programming language which name\'s is python')
print(s1)
print(s2)
print(s3)
print(s4)'''

# membership , strip , and replace in string ->
# membership ->
# in operater ->
'''demo = ("we are learning string in python")
print("string" in demo)

# not in operater ->
print("python" not in demo)'''

# comparision of strings ->
'''print ("python" == "python ")

# removing spaces from string - strip() ->
s1 =("python ")
print(s1.strip() == "python")'''

# replace in string ->
'''s1 =("we are learning string in python")
print(s1)
print(s1.replace("python", "python2"))
print(s1)'''

#  counting substring from a string
# count()
# string.count(substring)

'''s1 = "we are learning string in python. python is fun"
# print(s1.count("e"))
# print(f"occurence of python is {s1.count("python")}")
s2 =" "
print(f"occurence of spaces is {s1.count(s2)}")'''

# upper() , lower() , title() , capitalize() ->
'''s1 ="we are learning string in python."
print(s1.upper())
print(s1.lower())
print(s1.title())
print(s1.capitalize())'''

# starting and ending of string ->
# starting function -> startwith() - string.startwith(substring)
'''s1 ="we are learning string in python."
print(s1.startswith("w"))
# endwith function -> endwith() - string.endwith(substring)
print(s1.endswith("."))'''