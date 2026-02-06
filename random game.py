import random 

playing=True
number = str(random.randint(1,100))

print("DEBUG: Number is ", number)

print("I will generate a random number between 1 and 100, and you will try to guess it.")

while playing:
    guess = input("What is your guess? ")

    if guess == number:
        print("Congratulations! You guessed the number! It was ", number)
        break
    else:
        print("Sorry, that is not correct. Try again!")