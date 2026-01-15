# num1=eval(input("Enter the number1:--"))
# num2=eval(input("Enter the number2:--"))
# userCH=input("Enter the choice(+,-,/,*) :")

# match userCH:
#     case '+':
#         print(num1+num2)
#     case '-':
#         print(num1-num2)
#     case '/':                #it is used in fixed case.
#         print(num1/num2)
#     case '*':
#         print(num1*num2)
#     case _:
#         print("Invalid operations.")
        
# num1=eval(input("Enter the first number:"))
# num2=eval(input("Enter the second number:"))
# userCH=input("Enter the choice(+,-,*,/)")

# match userCH:
#     case "+":
#         print(num1+num2)
#     case "-":
#         print(num1-num2)
#     case "*":
#         print(num1*num2)
#     case "/":
#         print(num1/num2)
#     case _:
#         print("Invalid operators.")

num1=eval(input("Enter the first number:"))
num2=eval(input("Enter the number1:"))
user=input("Enter the symbol(+,-,*,/)")

match user:
    case "+":
        print(num1+num2)
    case "-":
        print(num1-num2)
    case "*":
        print(num1*num2)
    case "/":
        print(num1/num2)
    case _:
        print("Invalid operator")
        
    
        