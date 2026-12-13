import random

# Function to play the guessing game
def guessing_game():

    print("\nWelcome to Number Guessing Game!")

    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)

    attempts = 0

    print("I have selected a number between 1 and 100.")

    # Repeat until the correct number is guessed
    while True:

        try:
            guess = int(input("Enter your guess: "))

            attempts += 1

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")

            elif guess < secret_number:
                print("Too low! Try a higher number.")

            elif guess > secret_number:
                print("Too high! Try a lower number.")

            else:
                print("\nCongratulations! You guessed correctly!")
                print("The correct number is:", secret_number)
                print("Total attempts:", attempts)
                break

        except ValueError:
            print("Invalid input! Please enter a number.")


# Allow the user to play multiple rounds
while True:

    guessing_game()

    play_again = input("\nDo you want to play again? (yes/no): ")

    if play_again.lower() != "yes":
        print("\nThank you for playing!")
        print("Game ended.")
        break