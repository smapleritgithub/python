#String
#A string is sequence of characters enclosed within single,double or triple quotes.

# print('Hello')  #In a single quotation.
# print("Hello")  #In a double quotation.
# print('''Hello''')  #in  a triple quotation.


#Slicing

# w="Bishal"
# print(w[0])  #From a left side. It starts from a 0 index.
# print(w[-1]) #From a right side.It starts from a -1 index.
# print(w[0:4]) #slicing from one point to another.
# print(w[0:])  #slicing from start to end.
# print(w[0::2]) #it gives the result starting from ero with the increment in 2.
# print(w[-1::-1]) #it gives the result starting from -1 with the increment by 1 step.
# print(w[-1:1:-1]) #it gives the result starting from -1 with ending index 1 with the increment by 1 from right side.

#Strings Methods.
#There are several methods and they are:
#1.len Method
# w="Bishal"
# t=len(w)
# print(t) #total length of characters is 6.

# w="Bishal"
# t=len(w)             

# for a in range(t):
#     print(a,w[a])
    
# #it gives the result as this types:  
# 0 B
# 1 i
# 2 s
# 3 h
# 4 a
# 5 l

#

# #Some functions of strings.


# #1.lower
# a="Bishal"    #bishal as output.
# print(a.lower())


# #2.upper
# a="Bishal"     #BISHAL as output.
# print(a.upper())


# #3.capitalize
# a="bishal"    #Bishal as output.
# print(a.capitalize())


# #4.title
# a="My name is Bishal regmi"  #My Name Is Bishal Regmi as output
# print(a.title())


# #5.strip
# a=" UserName " #it helps to remove the spaces from left side and right side.
# print(a.strip())


# #6.replace
# a="My name is Bishal Regmi."    #it gives the result as My name is Bishnu Regmi.
# print(a.replace("Bishal","Bishnu"))


# #7.split()
# a="My name is Bishal Regmi."
# print(a.split()) #['My', 'name', 'is', 'Bishal', 'Regmi.']  as output.


# #8.find()
# a="Bishal"
# print(a.find("B"))  #it helps to find the index of given string.


# #9.Len()
# a="Bishal"  #it gives the length of any string.
# print(len(a))


# #10.islower()
# a="Bishal"
# print(a.islower())  #it helps to check the a is in lowercase,then it gives the True result,then it gives the False result.


# #11.isupper()
# a="Bishal"
# print(a.isupper())  #it helps to check the a is in uppercase.then it gives the True result,then it gives the False result.


# #12.istitle()
# a="Bishal"
# print(a.istitle())  #it gives the result if the string is in title case,it become true.


# #13.isalpha()
# a="Bishal"          #it gives the true result,if all the string has the alphabets.
# print(a.isalpha())


# #14.isdigit()
# a="123"            #it gives the true result,if all the string has the digits.
# print(a.isdigit())


# #15.isalnum()
# a="hello123"       #it gives the true results,if there are both the alphabets and number.
# print(a.isalnum())

# #16.isspace()
# a=" "              #if there is space it gives the True result otherwise it gives the False result.
# print(a.isspace())

# #17.startswith()
# a="Welcome to the Wscubetech."
# print(a.startswith("W")) #it starts with W then it gives the True result.

# a="Welcome to the Wscubetech."
# print(a.startswith("Welcome",0,15)) #it gives the True result.

# #18.endswith()
# a = "Welcome to the Wscubetech."
# print(a.endswith("ch."))      #it gives the True result ,if the ending sequence of string is in variable.

#19
#Format string.
# name="Bishal Regmi"
# age=26

# print(f"My name is {name} and age is {age}.")