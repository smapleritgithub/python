# #add and remove elements from the list.

# # Initial list
# my_list = [1, 2, 3, 4, 5]
# print("Original list:", my_list)

# # -----------------------
# # 1. Add elements
# # -----------------------

# # Add element at the end using append()
# my_list.append(6)
# print("After append(6):", my_list)     #[1, 2, 3, 4, 5, 6]

# # Add multiple elements at the end using extend()
# my_list.extend([7, 8])
# print("After extend([7, 8]):", my_list)  #[1, 2, 3, 4, 5, 6, 7, 8]

# # Insert element at a specific position using insert(index, element)
# my_list.insert(2, 99)  # Insert 99 at index 2
# print("After insert(2, 99):", my_list)   # [1, 2, 99, 3, 4, 5, 6, 7, 8]

# # -----------------------
# # 2. Remove elements
# # -----------------------

# # Remove by value using remove()
# my_list.remove(99)  # Remove first occurrence of 99
# print("After remove(99):", my_list)   #[1, 2, 3, 4, 5, 6, 7, 8]

# # Remove last element using pop()
# last_element = my_list.pop()      #
# print("After pop():", my_list, "| Removed:", last_element)

# # Remove element at specific index using pop(index)
# second_element = my_list.pop(1)  # Remove element at index 1
# print("After pop(1):", my_list, "| Removed:", second_element)

# # Remove all elements (clear the list)
# my_list.clear()
# print("After clear():", my_list)


