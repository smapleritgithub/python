#Write a Python statement to find the key having the minimum value in a dictionary.
# word_count = {
#     'python': 3,
#     'is': 1,
#     'easy': 2
# }

# min_word = min(word_count, key=word_count.get)
# print(min_word)

# word_count={
#     'python':3,
#     'is':1,
#     'easy':3
# }
# min_word=min(word_count,key=word_count.get)

# word_count = {}



#This is important and useful.

# word_count = {}

# n = int(input("Enter number of words: "))

# if n <= 0:
#     print("Number of words must be greater than 0")
# else:
#     for i in range(n):
#         word = input(f"Enter word {i+1}: ")
#         count = int(input(f"Enter count for '{word}': "))
#         word_count[word] = count

#     min_word = min(word_count, key=word_count.get)

#     print("Dictionary:", word_count)
#     print("Word with minimum value:", min_word)


n={
    'Alice':50,
    'Bob':60,
    'Martin':70
}
for k,v in n.items():
    print(k,v)

