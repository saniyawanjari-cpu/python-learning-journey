# practice set's first question #
# Write a program to print Twinkle twinkle little star poem in python.

print ('''
Twinkle, twinkle little star
How I wonder what you are
Up above the world so high
Like a diamond in the sky
Twinkle, twinkle little star
How I wonder what you are.
Twinkle, twinkle little star
How I wonder what you are
Up above the world so high
Like a diamond in the sky
Twinkle, twinkle little star
How I wonder what you are.
''')

# Use REPL and print the table of 5 using it.
# in poweshell by writing python and 5*1....etc

# Install an external module and use it to perform an operation of your interest.
# pyttsx--python text to speech

import pyttsx3
engine = pyttsx3.init()
engine.say("HELLO SANIYA, RISE AND SHINE BABY ")
# engine.say('''
# Twinkle, twinkle little star
# How I wonder what you are
# Up above the world so high
# Like a diamond in the sky
# Twinkle, twinkle little star
# How I wonder what you are.
# Twinkle, twinkle little star
# How I wonder what you are
# Up above the world so high
# Like a diamond in the sky
# Twinkle, twinkle little star
# How I wonder what you are.
# ''')
engine.runAndWait()

# Write a python program to print the contents of a directory using the os module. Search
# online for the function which does that.


import os

# Specify the directory path
path = "/JAVA"

# Print the contents of the directory
print("Contents of the directory:")

for item in os.listdir(path):
    print(item)
