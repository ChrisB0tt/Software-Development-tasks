import random


def play_single_round():
    random_number = random.randint(1, 100)  # generates a number between 1-100
    attempts = 0  # attempts of the user 
    max_attempts = 10  # Maximum attempts for the user
    print("You have 10 attempts to guess the number")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter a guess: "))  # Enter the user's attempt 
            attempts += 1  # Adds 1 to the attempts for the user

            if guess < random_number:
                print("Too low!")
                print(f"You have {max_attempts - attempts} left.")
            elif guess > random_number:
                print("Too high!")
                print(f"You have {max_attempts - attempts} left.")
            else:
                print(f"Guess is correct, the hidden number was {random_number}")
                break
        except ValueError:  # If the user types a non-integer e.g "A" or "Hello" It will show an error
            print("Please enter a number:  ")

    return attempts  # Returns the number of attempts the user had


def play_game():
    total_rounds = 3  # Amount of rounds the user has
    total_score = 0  
    print("Welcome")
    for rounds in range(1, total_rounds + 1):
        print(f"Current Round: {rounds}")
        attempts = play_single_round()  # With the return attempts, it will give the computer the attempts of the user
        total_score += attempts  # Total score will be added with all the attempts the user has
    print("Game Over")
    print(f"Your total score is {total_score}")

    average_attempts = total_score / total_rounds  # Calculates average score 
    print(average_attempts)

    if average_attempts <= 7:
        print("Excellent guessing skills!")
    elif 7 < average_attempts <= 9:
        print("Good Job!")
    else:
        print("Better luck next time!")


if __name__ == "__main__":  # Initialises the game 
    play_game()
