import random

# generating random number
guessed_number = random.randint(1, 100)


count = 0
max_count = 3

while count < max_count:
    # Taking user input
    user_number = input("enter number from 1 to 100 :-->  ")

    # increase attempt count
    count += 1

    # checking the user guesses
    if int(user_number) < guessed_number:
        print("Too low")
    elif int(user_number) > guessed_number:
        print("Too high")
    else:
        print("Congratulations! You guessed correctly.")
        break

    # Display remaining attempts
    remaining_attempts = max_count - count

    if remaining_attempts > 0:
        print(f"Try again! {remaining_attempts} attempts remaining.")
    else:
        print(f"Game Over! The correct number was {guessed_number}.")
