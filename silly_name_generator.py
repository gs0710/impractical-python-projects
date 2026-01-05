import random

# list of first name words
first_names = [
    "Crazy", "Happy", "Lazy", "Funky", "Brave",
    "Sneaky", "Wild", "Silly", "Lucky", "Angry"
]

# list of second name words
last_names = [
    "Banana", "Tiger", "Monkey", "Wizard", "Pirate",
    "Ninja", "Robot", "Panda", "Dragon", "Unicorn"
]

# randomly choose one word from each list
first = random.choice(first_names)
last = random.choice(last_names)

# print the silly name
print("Your silly name is:", first, last)
