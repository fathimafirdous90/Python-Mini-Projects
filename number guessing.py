import random
computer_number = random.randint(1,10)
print ("number guessing Game")
print ("i have selected one number, guess it")
while True:
    user_guess = int(input ("Tell me what you have guessed"))
    if user_guess ==computer_number:
        print("Congratulations you have guessed the right numebr")
        break
    elif user_guess>computer_number:
        print("Too High! Guess bit less numebr")
    else:
        print ("Too low! Guess bit High number")
