#check it is palindrome or not.

text=input("Enter a string:")

if text==text[::-1]:
    print('Palindrome.')
else:
    print('It is not a palindrome.')
    
test=input("Enter a string:--")
if test==test[::-1]:
    print("Palindrome")
else:
    print("It is not a palindrome")
    
test=input("Enter a string:")

if test==test[::-1]:
    print("It is palindrome")
else:
    print("It is not a palindrome.")