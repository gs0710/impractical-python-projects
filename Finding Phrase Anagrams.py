from collections import Counter
name = "clint eastwood"
name = name.replace("","")
dictionary = ["old ", "west","action", "tone","east", "wood"]
name_count = Counter(name)
print("Possible Words:")

for word in dictionary:
    word_count = Counter(word)
    if not (word_count - name_count):
        print(word)