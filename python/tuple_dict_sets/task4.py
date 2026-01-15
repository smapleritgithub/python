#Program: Group Words by Length (Using Dictionary)

sentence = input("Enter a sentence: ")

words = sentence.split()
group_by_length = {}

for word in words:
    length = len(word)
    
    if length not in group_by_length:
        group_by_length[length] = []
        
    group_by_length[length].append(word)

print(group_by_length)

#output as {2: ['My', 'is'], 4: ['name'], 6: ['Bishal'], 5: ['Regmi']}
