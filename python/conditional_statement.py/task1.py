#Write a python program to check if the number is positive,negative or Zero.

num=eval(input("Enter the number:"))

if num>0:
    print(f"{num} is Positive Number.")
elif num==0:
    print("It is ero")
else:
    print(f"{num} is negative number.")