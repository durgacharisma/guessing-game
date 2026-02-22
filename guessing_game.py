import random

def number_guessing_game():
    print("🎯 Welcome to the Number Guessing Game!")
    print("I am thinking of a number between 1 and 100.")
    print("Try to guess it!\n")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        user_input = input("Enter your guess (or type 'exit' to quit): ")

        # Input validation
        if user_input.lower() == "exit":
            print(f"\nYou quit the game. The number was {secret_number}.")
            break

        if not user_input.isdigit():
            print("❌ Invalid input! Please enter a valid number.\n")
            continue

        guess = int(user_input)
        attempts += 1

        if guess < 1 or guess > 100:
            print("⚠️ Please guess a number between 1 and 100.\n")
        elif guess < secret_number:
            print("📉 Too low! Try again.\n")
        elif guess > secret_number:
            print("📈 Too high! Try again.\n")
        else:
            print(f"🎉 Congratulations! You guessed the number in {attempts} attempts.")
            break

if __name__ == "__main__":
    number_guessing_game()