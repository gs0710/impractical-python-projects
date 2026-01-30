from collections import defaultdict

words = ["Listen", "silent", "enlist", "hello", "below", "elbow"]
anagrams = defaultdict(list)

for word in words:
    key = ''.join(sorted(word))
    anagrams[key].append(word)
    
print("Anagrams Groups:")
for group in anagrams.values():
    if len(group)>1:
        print(group)