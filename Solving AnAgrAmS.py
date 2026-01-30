words = ["Live", "Evil", "dog", "god", "cat", "act"]
palingrams = []
for word in words:
    rev = word[::-1]
    if rev in words and word != rev:
        palingrams.append((word, rev))
         
print("palingrams:")
for p in palingrams:
    print(p)