import random


user_choice = 0
ai_choice = 0
user_score = 0
ai_score = 0

rock = 0
paper = 1
scissors = 2

print("Welcome to Rock, Paper, Scissors!")
print("Please choose:")
print("0 - Rock")
print("1 - Paper")
print("2 - Scissors")

for i in range(3):
    while True:
        try:
            user_choice = int(input("Enter your choice (0, 1, or 2): "))
            if user_choice in [0, 1, 2]:
                break
            else:
                print("Invalid choice. Please enter 0, 1, or 2.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    user_choice = int(input("Enter your choice (0, 1, or 2): "))
    ai_choice = random.randint(0, 2)

    print(f"You chose: {user_choice}")
    print(f"AI chose: {ai_choice}")

    if user_choice == ai_choice:
        print("It's a tie!")
    elif (user_choice == rock and ai_choice == scissors) or (user_choice == paper and ai_choice == rock) or (user_choice == scissors and ai_choice == paper):
        print("You win!")
        user_score += 1

    else:
        print("AI wins!")
        ai_score += 1

print(f"Final Score - You: {user_score}, AI: {ai_score}")


class Game:
    def __init__(self):
        self.user_score = 0
        self.ai_score = 0

    def play_round(self, user_choice):
        ai_choice = random.randint(0, 2)
        print(f"You chose: {user_choice}")
        print(f"AI chose: {ai_choice}")

        if user_choice == ai_choice:
            print("It's a tie!")
        elif (user_choice == rock and ai_choice == scissors) or (user_choice == paper and ai_choice == rock) or (user_choice == scissors and ai_choice == paper):
            print("You win!")
            self.user_score += 1
        else:
            print("AI wins!")
            self.ai_score += 1

    def display_final_score(self):
        print(f"Final Score - You: {self.user_score}, AI: {self.ai_score}")