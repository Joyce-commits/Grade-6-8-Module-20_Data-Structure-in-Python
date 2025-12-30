import random
import sys

def guess_the_number_game():
    """
    A simple number guessing game that provides hints on incorrect guesses.
    """
    # 1. Generate a random secret number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10
    hint_thresholds = [1, 3, 6]  # Provide hints at these attempt numbers

    print("\n Welcome to 'Guess the Number'! ")
    print(f"I've picked a secret number between 1 and 100. You have {max_attempts} attempts.")

    while attempts < max_attempts:
        try:
            # 2. Get user input
            guess_input = input(f"\nAttempt {attempts + 1}/{max_attempts}: Enter your guess: ")
            guess = int(guess_input)

            # 3. Increment attempts
            attempts += 1

            # 4. Check the guess
            if guess == secret_number:
                print(f"\n Congratulations! You guessed the number {secret_number} correctly in {attempts} attempts! ")
                return  # End the game function

            elif guess < secret_number:
                feedback = "Too low!"
            else:
                feedback = "Too high!"

            print(f" Incorrect. {feedback}")

            # 5. Drop hints on specific attempts
            if attempts in hint_thresholds:
                if attempts == 1:
                    print(f"\n Hint: The number is {'even' if secret_number % 2 == 0 else 'odd'}.")
                elif attempts == 3:
                    print(f"\n Hint: The number is divisible by 5? {'Yes' if secret_number % 5 == 0 else 'No'}.")
                elif attempts == 6:
                    # Provide range hint
                    lower_bound = max(1, secret_number - 20)
                    upper_bound = min(100, secret_number + 20)
                    print(f"\n Hint: The number is somewhere between {lower_bound} and {upper_bound}.")

        except ValueError:
            # Handle non-integer input gracefully
            print("Invalid input. Please enter a whole number.")
            continue # Don't count invalid inputs as an attempt

    # 6. If attempts run out
    print(f"\n Game over! You ran out of attempts.")
    print(f"The secret number was {secret_number}.")

if __name__ == "__main__":
    # Ensure the script runs when executed directly
    try:
        guess_the_number_game()
    except KeyboardInterrupt:
        # Handle graceful exit if the user presses Ctrl+C
        print("\nGame exited.")
        sys.exit(0)