#loop
# loop is used to repeated the task.

#There are two types of loops and they are
# 1.For loop.
#2.While loop.

#1.For loop
#For loop is used to iterate over a sequence (like a list,tuple,dictionary,string or range of a number.)

# for i in range(5,10):
#     print(i)
#Range functions.
# for i in range(1,12,2):#start,end,step
#     print(i)

# for a in range(10):
#     print(a,"Bishal")

# for a in range(1,21,2):
#     print(a,"Bishal Regmi")


# a=['Banana','litchi','Grapes']
# for i in a:
#     print(i)

# a="Banana"
# for i in a:
#     print(i)   #it iterates a strings.

# a=[10,20,30,40,50]
# for i in a:        #listing iterates.
#     print(i)









#Nested for loop.

# for n in range(1,10):
#     print(n,end=" ")  #end='' gives the result in one line.

# for r in range(1,5):     #it gives the result as:
#     for i in range(1,5):   #1234
#         print(i,end=' ')   #1234
#     print('')              #1234
#                            #1234


# multiplication table

# for a in range(1,11):
    
#     for i in range(1,11):
#         print(a,'*',i,'=',a*i) 
#     print('')


a=[10,20,30,10,20]
print(list(set(a)))