import random 

choices = ["rock", "paper", "scissors"]
computer = random.choice(choices)

print("Rock, Paper, Scissors Game!")
user = input("choose one - rock, paper or scissors: ").lower()

print("computer chose:", computer)
print("You chose:", user)

if user == computer
print("it's a Draw!")
elif user == "rock" and computer == "scissors":
print("You Win!")
elif user == "paper" and computer == "rock":
print("You Win!")
elif user == "scissor" and computer == "paper":
print("You Win!")
else:
print("computer Wins!")
