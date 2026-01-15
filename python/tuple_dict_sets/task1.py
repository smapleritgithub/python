#Write a Python program to count the frequency of words in a sentence using a dictionary.

# sentence = "python is easy and python is powerful"

# # convert sentence to lowercase and split into words
# words = sentence.lower().split()

# word_count = {}

# for word in words:
#     if word in word_count:
#         word_count[word] += 1
#     else:
#         word_count[word] = 1

# print(word_count)

# Taking Sentence from User (Optional)


# sentence = input("Enter a sentence: ")

# words = sentence.lower().split()
# word_count = {}

# for word in words:
#     word_count[word] = word_count.get(word, 0) + 1  #Increases the count by 1 every time the word appears.

# print(word_count)


sentence=input("Enter a sentence:--")
words=sentence.lower().split()
word_count={}

for word in words:
    word_count[word]=word_count.get(word,0) +1
    
print(word_count)

