#number pyramid.

# for i in range(1,6):
#     for a in range(1,i+1):
#         print(a,end='')
#     print('')

# num=int(input("Enter the number."))

# for i in range(1,num+1):
#     print(i,end='')

#using user input.

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
