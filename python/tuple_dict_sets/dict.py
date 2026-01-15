#Dictionary.
#1.An unordered ,mutable,collection of key value pairs.
#2.Defined using curly brackets.{}

#eg:
# my_dict={"name":"Bishal Regmi",'age':26}
# print(my_dict)

#Key features.
#1.Keys must be unique.
#2.Values can be any type.
#3.supports dynamic types.

# list={
#     'id':1,
#     'name':'Bishal Regmi',
#     'age':26,
#     'courses':['python','Django','Javascript']
# }
# print(list.get('key'))

# student={
#     "sto1":["Ram Bhusal","ram@gmil.com"],
#     'sto2':['Bishal Regmi',"bsalregmi33@gmail.com"],
#     'sto3':['Bhairav Bhandari','bhairav@gmail.com']
# }
# print(student)
# print(student)
# print(student.keys()) #it provides the keys in list as this dict_keys(['sto1', 'sto2', 'sto3'])

# for key in student.keys():  #it gives the keys value in iterable form.
#     print(key,student[key])

# for v in student.values():  #it gives the result as ['Bhairav Bhandari', 'bhairav@gmail.com']
#     print(v)

# for key,value in student.items():
#     print(key,value)            #sto2 ['Bishal Regmi', 'bsalregmi33@gmail.com'] 
#                                 #sto3 ['Bhairav Bhandari', 'bhairav@gmail.com'] 
#                                 #it gives the key and values.




# d={
#     "name":"Bishal Regmi",
#     'age':26,
#     'email':'bsalregmi333@gmail.com',
#     'contact':9821052238
# }
# print(d['name'])

# for key in d.keys():
#     print(key)
    
# for value in d.values():
#     print(value)
    
# for item in d.items():
#     print(item)



# d={
#     "name":"Bishal Regmi",
#     "courename":"python",
#     "email":"bsalregmi333@gmail.com",
#     "phone":9821052238
# }
# d['phone']=9819876543    #this is the updated phone number.
# d['email']="sachin@gmail.com" #this is the updated email.
# d.update({"name":"Bishal Bhusal",'course':'javascript'})
# print(d)


# d={
#     "name":"Bishal Regmi",
#     "age":26,
#     "course":"python",
#     "email":"bsalregmi333@gmail.com"
# }
# # print(d)
# d.update({"name":"Deepak Regmi","age":30,"course":"Javascript"})
# print(d)  #we can update through the UPDATE function.



#Setdefault method.
# n={
#     "name":"Bishal Regmi",
#     "age":26,
#     "email":"bsalregmi333@gmail.com",
    
# }
# n.setdefault("duration","2 months") #it helps to add the default values as setdefault function.
# print(n)