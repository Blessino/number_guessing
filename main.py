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
        exit()

    print("Try again")
