def is_palindrome(word):
    return word == word[::-1]

words =[
    "Level", "Madam","python", "racecar",
    "Hello","noon", "world","Radar"
]
print("Palindromic found: \n")

for word in words:
    if is_palindrome(word):
        print(word)