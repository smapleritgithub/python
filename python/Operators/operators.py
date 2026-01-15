#Operators are used to perform operations on variables and values.

#1 Arithmetic operators.

# a=10
# b=30
# print(a+b)  #it gives the result 40. #addition
# print(a-b)  #it gives the result -20 #subtraction.
# print(a*b)  #it gives the result 300  #multiplication.
# print(a/b)  #it gives the result 0.333 #divide.
# print(20//3) #it gives the result exact whenever the values comes in points. #floor division.
# print(10%3) #it gives the reminder value.
# print(a**2) #it helps to provide the power of values.






#2.Comparison operator (Relational Operator)-compares values.

# a=10
# b=30

# print(a==b) #they are not equal so that it gives the result (False)

# print(a!=b) #they are not equal so that it gives the result true.

# print(a>b) #Here the,value of a is less,so the results comes False.

# print(a<b) #Here the,value of a is less,so the results come True.

# print(a>=b) #here the ,value of variable does not match,so the results comes False.

# print(a<=b) #here the,value of variable  match ,so the results come True.






# 3.Assignment operators.

# x=10   #it helps to assign the values in the variable.
# x+=60  #it add the values 60 in the original values x=10
# x-=10  #it subtracts the values from the original x by comparing with the current values of x.
# x *=2  #it multiplies the current values of x by the certain number i.e 2
# print(x)





#4.Logical Operators.
# x=10
# y=20
# z=30
# print(x<y and y<z)  #and gives the results when the both the condition is satisfied or true.

# print(x<y or z<y)  #OR gives results when only the one condition is true i.e true output.

#Example.
#and
# userName=input("Enter the UserName:") #If the user put the required answer
# password=input("Enter the Password:")#then it gives the True result otherwise 
                                    #it gives the False result.

# print(userName=="Bishal" and password=="admin123")



#or
# math=40
# nepali=60
# social=67     #it gives the True results if only one condition is true.
# account=34
# economics=56
# print(math<35 or nepali<35 or social<35 or account<35 or economics<35)

#not 
# print(not 10==10)  #it give the results False when it is true and gives the 
                    #  true results when it is False.
                    
                    
                    
# 5.Identity operators.

# x=[1,2,3]    #here the value of x is gone to the y as exact same to the x.
# y=x
# z=[1,2,3]
# print(x is y)
# print(x is not y)

# x=10
# y=10
#here is ==
#here is not !=
# print(x is y)


#6.Membership Operators.
# x="Bishal"
# print("B" in x) #if the B in the x variable then it gives the True result.

# x="Bishal"
# print('n' not in x)  #it has no n values in x variable then it provides the True result.


# l=[10,20,30]
# print(30 in l)  #it has the 30 in l variable so it gives the True result.

