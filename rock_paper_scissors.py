import random
while True:
    user_actions = input("Enter a choice (rock, paper, scissors): ")
    possible_actions = ["rock", "paper", "scissors"]
    computer_actions = random.choice(possible_actions)
    print(f"\nYou chose {user_actions}, computer chose {computer_actions}.\n")

    if user_actions == computer_actions:
        print(f"Both players selected {user_actions}. It's a tie!")
    elif user_actions == "rock":
        if computer_actions == "scissors":
            print("Rock smashes scissors! You win!")
        else:
            print("Paper covers rock! You lose.")
    elif user_actions == "paper":
        if computer_actions == "rock":
            print("Paper covers rock! You win!")
        else:
            print("Scissors cuts paper! You lose.")
    elif user_actions == "scissors":
        if computer_actions == "paper":
            print("Scissors cuts paper! You win!")
        else:
            print("Rock smashes scissors! You lose.")

    play_again = input("Play again? (yes/no): ")
    if play_again != "yes":
        break
    