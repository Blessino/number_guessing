import random

count = 0
while count <= 3:
    # Taking user input
    user_number = input("enter number from 1 to 100 :-->  ")
    # generating random number
    guessed_number = random.randint(1, 100)
    # increase count
    count += 1

    if user_number == "exit":
        exit()
    # checking the number
    if int(user_number) < guessed_number:
        print("Too low")
    elif int(user_number) > guessed_number:
        print("Too high")
    elif int(user_number) == guessed_number:
        print("correct")

    print("Try again")
