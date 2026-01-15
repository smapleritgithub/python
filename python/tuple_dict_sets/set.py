#set
#A set is a unordered collection data type that stores unique elements.
#sets are defined using curly braces {} or by using built-in function.

#An ordered,mutable,collection of unique elements.

#Key features.
#1.No duplicate values.
#2.Useful for membership testing.

# my_set={1,2,3,2,3}
# print(my_set)


# a={1,2,3,4}
# print(a[0])  #it doesnot give the answer because the slicing doesnot work in sets.


#Types Functions
# a={1,2,3,4,5}
# print(type(a)) #it gives the result as <class 'set'>


#Remove
# a={1,2,3,4,5}
# a.remove(1)    #it gives the result as {2, 3, 4, 5} it removes the 1 from the set.
# print(a)

#Union
# a={1,2,3}
# b={2,3,4}
# c=a.union(b)
# print(c)      #it combines the value of a and b from the Set not repeating the value.


#intersection.
# a={1,2,3,4}
# b={3,4,5,6}        #{3, 4} as output.It gives the common value from the set.
# c=a.intersection(b)
# print(c)


#difference
# a={1,2,3}
# b={3,4,5}
# # c=a.difference(b)  #it gives the result ecluding the common value compare  
                         #to the b with only the value of variable a.
# print(c)


# or
# s1={1,2,3,4}
# s2={2,3,4}      Output:{1}
# s3=s1-s2
# print(s3)