import random 

key = random.randint(1,100)
while True :
    guess = int(input("Guess the number  between 1 and 100:  "))
    if not(guess >= 1 and guess <= 100) :
        print("please enter a valid number ")
    else :
        if guess == key :
          print("congratulations , you guessed the number !")
          break
        elif guess < key :
            print("Too low !")
        else :
            print("Too high !")
        