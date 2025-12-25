import random
playing = True
number = str(random.randint(10,20))

print("i will genrate a number between 10 to 20, and you have to guess the number one digit at a time")
print("the game ends when you get 1 hero!!")
while playing:
    guess = input("enter your guess:")
    if number == guess:
        print("you guessed the number correctly!! you are a hero")
        print("the number was:", number)
        break
    else:
        print("wrong guess, try again!")