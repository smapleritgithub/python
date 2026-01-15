# Q: Write a Python program to swap keys and values in a dictionary.

#method  1

word_count = {
    'python': 2,
    'is': 2,
    'easy': 1
}

swapped = {}

for word, count in word_count.items():
    if count not in swapped:
        swapped[count] = []
    swapped[count].append(word)

print(swapped)
