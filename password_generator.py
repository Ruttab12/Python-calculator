import random
import string

print("Password Generator")

length = int(input("How many letters do you want in your password? "))

letters = string.ascii_letters + string.digits + string.punctuation

password = ""
for i in range(length):
  password = password + random.choice(letters)

print("Your new password is:", password)
