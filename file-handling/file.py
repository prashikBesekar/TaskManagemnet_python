#Write
# file = open("myfile.text","w")
# file.write("write the name on python dev ")
# file.write("write one more line")
# file.close()

# file = open('prashik.text',"w")
# file.write("hey Prashik ! whats going on you life now")
# file.write("write one more line")
# file.close()
#add
# file = open("prashik.text","a")
# file.write(" & write the name on python dev ")
# file.write("write one more line")
# file.close()

#Read
file = open("prashik.text","r")
content = file.read()

# print("content of file",content)
# file.close()

# with-open
# with open("myfile.text","r") as file:
#     print(file.read())

# Read line by line
# with open("myfile.text","r") as file:
#     for line in file:
#         print("got line",line.strip())

#Notes App
# def save_note(note):
#     with open("notes.text","a") as file:
#         file.write(note + '\n')

# def read_note():
#     with open("notes.text","r") as file:
#         print(file.read())

#save the note
# save_note("Kal kaam jaldi khatam karna hai")
# save_note("Python seekh ke paisa kamaana hai")

#Read all note
# read_note()

# import os
# if os.path.exists("notes.text"):
#   os.remove("notes.text")
#   print("Remove the file")

# else:
#     print("did not the file")