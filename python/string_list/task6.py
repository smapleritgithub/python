#Built in method to find the min and max.
numbers = [10, 25, 5, 40, 15]

print("Minimum value:", min(numbers))
print("Maximum value:", max(numbers))

#using loops.
numbers = [10, 25, 5, 40, 15]

min_val = numbers[0]
max_val = numbers[0]

for num in numbers:
    if num < min_val:
        min_val = num
    if num > max_val:
        max_val = num

print("Minimum value:", min_val)
print("Maximum value:", max_val)

number=[10,20,30,40,50]
min_value=number[0]
max_value=number[0]

for num in number:
    if num<min_value:
        min_value=num
    if num>max_val:
        max_val=num
        
print("Minimum value:",min_value)
print("max_value",max_value)

