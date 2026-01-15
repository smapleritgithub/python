# # given two list ,find the common elements between them and store them in a new list.
# #shorcut method.
# list1 = [1, 2, 3, 4, 5]
# list2 = [4, 5, 6, 7]

# common = list(set(list1) & set(list2))
# print(common)


# #interview friendly.

# list1 = [1, 2, 3, 4, 5]
# list2 = [4, 5, 6, 7]

# common = []
# for item in list1:
#     if item in list2 and item not in common:
#         common.append(item)

# print(common)

list1=[1,2,3,4,5]
list2=[2,3,4,5]

common=[]

for item in list1:
    if item in list2 and item not in common:
        common.append(item)
        
print(common)