import random 

secret = random.randint(1, 10)
print("I am thinking of a number between 1 and 10")

guess = 0
while guess != secret:
  guess = int(input("Guess the number: "))
  if guess < secret:
    print("Too low! Try again")
  elif guess > secret:
    print("Too high! Try again")
  else:
    print("Yay! You guessed it!")
