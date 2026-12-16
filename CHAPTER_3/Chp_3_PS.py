# Write a python program to display a user entered name followed by Good Afternoon using
# input() function.
name = str(input("Enter  name- "))
# greeting = "Good After noon Mr./Mrs.--",name
# print (greeting)

# BETTER WAY  
print(f"Good afternoon {name}")


#2. Write a program to fill in a letter template given below with name and date.
letter = '''
Dear <|Name|>,
You are selected!
<|Date|>
'''
print(letter.replace("<|Name|>", "Saniya").replace("<|Date|>","12-09-2045"))

# Write a program to detect double space in a string
word = "Saniya is  a good girl"

print("find():", word.find("  "))

# Replace the double space from problem 3 with single spaces.

print(word.replace("  "," "))#ek new string create hui hai original change nahi hui hai  
print(word)#org o/p milega which means strings are immutable even if functions are running on them 

# . Write a program to format the following letter using escape sequence characters.
letter = "Dear Harry,\n\t this python course is nice.\n Thanks!"
print(letter)