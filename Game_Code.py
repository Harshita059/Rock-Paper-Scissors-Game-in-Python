import random

choices = ["Rock" , "Paper" , "Scissors"]
user_score = 0
computer_score = 0
print("Welcome to the Rock, Paper, Scissors Game!!")
while True:
    user_choice = input("Enter your choice(Rock, Paper, Scissors) or type Quit to exit:" )
    if user_choice == "Quit":
        break
    computer_choice = random.choice(choices)
    if user_choice not in choices:
        print("Invalid choice! Please try again ")
    elif  user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "Rock" and computer_choice == "Scissors" or
           user_choice == "Scissors" and computer_choice == "Paper" or
             user_choice == "Paper" and computer_choice == "Rock"):
        print("You win!" )
        print(f"Your Choice {user_choice} beats the {computer_choice}..")
        user_score += 1
    else:
        print ("You Lose!")
        print(f"Your Choice {user_choice} loses to {computer_choice}..")
        computer_score += 1
print(f"Your Score: {user_score} and Computer Score: {computer_score}")
print("------ Game Over ------") 
if user_score > computer_score:
    print("Congratulations! You won the game....")
else:
    print("Better Luck next time! You lost the game....")