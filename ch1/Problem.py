#problem1: print "Hattimatim tim Poem"

print('''
      Hattimatim tim, 
      tara mathe pare dim
      tader khara duti singh
      tara hattimatim tim''')

#problem2: use rapel and print the table of 5 in it

""" write 'python' in terminal and b
uilt in module will present there and
 rapel is present.. then do 5*1, 5*2, 5*3 .... and so on
"""

#problem3: install external module na d use that module
import pyttsx3 
engine = pyttsx3.init()
engine.say("halar po, I am using an external module to speak this text.")
engine.runAndWait()

#problem4: write a program to show the directory content using os module
import os
directory_path = '/'
contents = os.listdir(directory_path)
for item in contents:
      print(item)

#problem5: use comment in problem4

#this is OS module to import content from system
import os
#this is directory path from where the content will be listed
directory_path = '/'
#use os module to list the module content
contents = os.listdir(directory_path)
#print the content of the directory
for item in contents:
      print(item)