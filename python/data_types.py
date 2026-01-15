'''
Python Data Types.

1.Number Types.
--int:5,100,-24
--float:3.24,2.38
--complex:2+5j

2.Sequence Types.
--str: "Hello"
--list :[1,2,3]
--tuple:(1,2,3)

3.Mapping Types.
--dict:{'name':'Bishal','age':35}

4.Boolean.
--True,False

5.set Type.
set:{1,2,3}

'''
#integer
# x=10           #it is immutable data types.
# print(x,type(x)) integer data types.


#Float 
# x=12.5     #it is a immutable data types.
# print(x,type(x))  #float data types.



#String
# name="Bishal Regmi"    #String data types.
# print(name,type(name))   #it is a immutable data types.



#list
# l=[12,34,56,"Bishal","Susmita"]  #it allocates values either integer or strings.
# print(l,type(l))  
##it is a mutable data types.



#Tuple

# a=(20)
# print(a,type(a)) #it has a type 'integer' since the value
                    #binded inside the small brackets.
                    
                    
# a=(10,20,'Hello')
# print(a,type(a))  #it is a tuple data types.


#Dictionary.

# dist={
#     'name':'Bishal Regmi',  #it returns the keyvalue pair.
#     'course':'Python'
# }
# print(dist,type(dist))  #In professionally ,variable name should be in camel case.


#Boolean
# status=True
# print(status,type(status)) #it gives the bool data type.


#Set
# s={1,2,3,4} #it avoids the duplicate value.
# print(s,type(s))  #it is a set data types.

# l=[1,2,3,4,12,3,4] #it gives the list in set values and avoid the 
# print(list(set(l)))     #duplicate values by using the (set)function.
                        #change into the list avoiding the duplicate values.
                        
                    
# l={1,2,3,12,3}
# print(list(set(l)))
