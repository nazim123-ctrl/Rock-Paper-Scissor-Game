import random

computer_dict = {1: "rock", 2: "paper", 3: "scissors"}
user_dict = {1: "rock", 2: "paper", 3: "scissors"}

def main():
    print("Welcome to the Rock, Paper, Scissors game!")
    user_score = 0
    computer_score = 0
    while True:
        print("\n1 for rock, 2 for paper, 3 for scissors")

        computer = random.randint(1, 3)  # This should be inside the function
        user = int(input("Enter your choice (1-3): "))

        if user not in user_dict:
            print("Invalid input! Please choose a number between 1 and 3.")
            return

        print(f"Your choice: {user_dict[user]}, Computer's choice: {computer_dict[computer]}")

        if computer == user:
            print("It's a draw!")
        elif (computer == 1 and user == 2) or (computer == 2 and user == 3) or (computer == 3 and user == 1):
            user_score += 1
            print(f"You won the game! Your score : {user_score} and Computer score : {computer_score}")
        else:
            computer_score += 1
            print(f"You lose the game! Computer score: {computer_score} and Your score : {user_score}")
            
            
  
main()

