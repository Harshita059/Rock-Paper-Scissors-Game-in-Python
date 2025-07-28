import random

target = random.randint(1,50)

print("Welcome to the number guessing game!")
attempts = 0
while True:


 userchoice = input("Guess the number between 1 to 50 or Quit :")
 if(userchoice == "Quit"):
    break
 userchoice = int(userchoice)

 if (userchoice > target):
    print("Guess a smaller number!")
    attempts += 1
    
 elif userchoice < target:
    print("Guess a larger number!")
    attempts += 1
       
 else:
    print("Congratulations! You Guessed the number!")
    print(f"You took {attempts} to guess the number {target}.....")

print("--------- GAME OVER ---------")
