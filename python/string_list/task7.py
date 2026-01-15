# #Removes duplicate values from a list.

# a=[10,20,30,10,20]     #[10, 20, 30] as output.
# print(list(set(a)))


numbers = [1, 2, 3, 2, 4, 1]

unique_numbers = []
for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print(unique_numbers)
