#To check either the number is even or odd.
# num=int(input("Enter the number:"))

# if num % 2== 0:
#     print(f"{num} is an even number")
# else:
#     print(f"{num} is a odd number")


#print the grade according to the marks given.
    
# marks=eval(input("Enter the marks:"))
# if marks>100 or marks<0:
#     print("Invalid marks")
# elif marks>=80:
#     print("Grade A")
# elif marks>=70:
#     print("Grade B+")
# elif marks>=60:               #elif is used to check the various condition.
#     print("Grade B")
# elif marks>=50:
#     print("Grade C+")
# elif marks>=40:
#     print("Grade C")
# else:
#     print("Fail")


num=eval(input("Enter the number:"))

if num>0:
    if num % 2 ==0:
        print("Positive even number.")
    else:
        print("Positive odd number")