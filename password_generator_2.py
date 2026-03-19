import random

letters = ['A', 'B', 'C', 'D', 'a', 'b', 'c', 'd']
numbers = ['1', '2', '3', '4', '5']
symbols = ['£', '$', '%', '&']

password_list = []

for  char in range(2):
    password_list.append(random.choice(letters))
for char in range(2):
    password_list.append(random.choice(numbers))
for char in range(2):
    password_list.append(random.choice(symbols))
random.shuffle(password_list)

password = ""
for char in password_list:
    password += char
print(f"Your final password is {password}")