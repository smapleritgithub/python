# file=open("database.py","w")  #w helps to override the content in the file.
# # file.write("Hello World\n")
# # file.write("Hello World Bishal\n")
# # file.write("Wscube tech.")   #it helps to write the single lines.
# file.writelines(["Welcome to the wscubetech\n","Hello World\n"]) #it helps to write the multiple lines.
# file.close()


# with open("database.py", "r") as file:  #it helps to read all the line.
#     print(file.read())



# with open("database.py",'r')as file:
#     print(file.readline())     #it helps to read only the line.



# with open("database.py",'r')as file:
#     print(file.read(6)) #it helps to read the fied character given.



# with open("database.py",'r')as file:
#     print(file.readline())
#     print(file.readline())  #it helps to read the file line by line.




# with open('database.py','r') as file:
#     list=file.readlines()
#     print(list)   #['Welcome to the wscubetech\n', 'Hello World\n']




# with open("database.py",'w') as file:
#     print(file.tell())   #Tell where the cursor is located.



# with open("database.py",'w')as file:
#     print(file.write("My name is Bishal Regmi\n"))
#     print(file.write("I am 26 years old."))



# with open("database.py",'w')as file:
#     print(file.write("My name is Bishal Regmi"))



# file=open("database.py",'a')
# file.writelines(["Ram\n","Shyam\n","Hari\n"])
# file.close()


# file=open("database.py","w+")  #Write and read
# file.write("Welcome to Bishal")
# file.seek(0)
# print(file.read())
# file.close()


# file =open("database.py",'w')
# print(file.writelines(['My name is Bishal Regmi\n','I am 26 years old.\n','I am a good student.']))
# file.close()



# with open("database.py",'r') as file:
#     print(file.readlines())



# with open("database.py",'r') as file:
#     data=file.read().split(" ")
#     print(data)
#     print("Word count",len(data))



# with open("database.py",'r') as file:
#     data=file.read()
#     file2=open("database1.py","w")  #methods of copying the file.
#     file2.write(data)
#     file2.close()
#     file.close()


# with open("database1.py",'a') as file:
#     print(file.write("My name is Bhawana Regmi."))  #it helps to app the content in the file.

    