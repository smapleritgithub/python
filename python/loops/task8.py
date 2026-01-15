# inverted Right-Angled Triangle



# rows=int(input("Enter the number of rows:"))

# for i in range(rows,0,-1):
#     print('*'*i)


#using nested loops.
# rows=int(input("Enter the number of rows:"))

# for i in range(rows,0,-1):
#     for j in range(i):
#         print("*",end="")
#     print('')
    
    
rows=int(input("Enter the number of rows:"))

for i in range(rows,0,-1):
    for a in range(i):
        print("*",end="")
    print('')