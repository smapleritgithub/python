#Tuple

#A tuple is immutable collection of items.
#Defined using parenthesis()
#can contain fix data types.
# eg:my_tuple=(1,"Hello",3.14) can contain fix data types


# Key features.
# Immutable(cannot be changed)
# supports indexing and slicing
# can be nested



# Lets see the example regarding tuple.
# t=(10,20,30,40,50)
# print(t)
# print(t[-1]) #it gives the last value as by using slicing.
# print(t[0])  #it gives the first value as by using slicing.



#iterating the tuple.
# t=(1,2,3,4,5)
# for n in t:   
#     print(n,end=' ')  #end='' gives the results in one line.



#Finding the indexing in the tuple.

# t=(1,2,3,4,5)
# print(t.index(2))  #if we provide the value,it can provide the index number.



#can count the number in tuple.

# t=(1,2,3,4,1,2,3)   #it gives the count of given numbers.
# print(t.count(1))

# Find the maximum numbers

# a=(1,2,3,4,5,6,10)
# print(max(a))      #it gives the  maximum numbers in  a tuple.


#Find the minimum numbers.

# a=(1,2,3,4,5,6,7,9)
# print(min(a))      #it gives the minimum numbers in a tuple.


#find the sum of given tuple.
# a=(1,2,3,4,5,6,7)
# print(sum(a))     #it provides the sum of tuple 