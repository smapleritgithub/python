#List
# A list in python is used to store multiple items in a single variable.
# python list are ordered and mutable,meaning you can modify their contents.
# list are created using big brackets [] and can hold different data types.

# fruits=['litchi','grapes','Mango']
# print("List of fruits:",fruits)

# a=['Fruits','litchi',20,40]  #it can stores various kinds of data types.
# print(a)
# print(a[-1]) #indexing from list.
# print(a[0])  #indexing from beginning.
# print(a[0:3])
# print(a[-1::-1])


#Iterating the lists.
# l=[1,2,3,4,5]  #it helps to find the length of list.
# t=len(l)

# for a in range(t):  #It helps to find the length of list and their positions.
#     print(a,l[a])


#methods in list are:


#1.append()
# a=[]
# a.append("Bishal Regmi")   #['Bishal Regmi', 'Radhika Regmi'] as output.
# a.append("Radhika Regmi")  #adds an items at the end.
# print(a)

# a=[1,2,3,4]
# print(a)     #[1, 2, 3, 4]  #helps to add the single element.
# a.append(3)
# print(a)     #[1, 2, 3, 4, 3]



#2.extend()
# a=['Bishal','Bhawana']
# b=['Lalit','Mandip']    #['Bishal', 'Bhawana', 'Lalit', 'Mandip'] as output.
# a.extend(b)             #it helps to add the multiple elements.
# print(a)

 


#3 insert()

# a=['ram','sita','gita']   #insert at specified index.
# a.insert(0,'Bishal')      #['Bishal', 'ram', 'sita', 'gita'] as output
# print(a)                   It gives the element on the 0 index




#4.pop()
# a=[1,2,3,4,5]
# a.pop()       #it automatically removes the last element of the a.
# print(a)

# a=[1,2,3,4,5]
# print(a.pop(0))  #it removes the element according to the indexing.
# print(a)



#5.remove
# a=[1,2,3,4,5]
# a.remove(1)    #it helps to remove the items according to the value.
# print(a)




#6.sort()
# a=[1,2,3,4,5]
# a.sort()      #it helps to sort the values in ascending order.
# print(a)




#7.reverse()
# a=[1,2,3,4,5]
# a.sort(reverse=True)   #it helps to sort the values in descending order.
# print(a)



# a=[10,20,30,40]
# a.reverse()
# print(a)       #This reverse function helps to reverse the element in the list.



#8.count()

# a=[1,2,3,4,5,2,3,4,1]
# print(a.count(1))      #it helps to count the number of values given.



#9.clear()
# a=[1,2,3,4,5,6,7]
# a.clear()             #it helps to clear all the element in the list.
# print(a)

# i want to see the indeing and value:
# list=[1,2,3,4,5]
# for index,value in enumerate(list):
#     print(index,value)
    
    