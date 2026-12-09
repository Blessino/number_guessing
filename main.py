import random

# Taking user input
user_number = int(input("enter number from 1 to 100 :-->  "))
# generating random number
guessed_number = random.randint(1, 100)


# checking the number
if user_number < guessed_number:
    print("Too low")
elif user_number > guessed_number:
    print("Too high")
else:
    print("correct")

print("Try again")
