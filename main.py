import random
playing = True
number = str(random.randint(10,20))

print('I will generate a number from 0 to 9, and you have to guess the nuber one digit at a time.')
print("The game end at a time.")

while playing:
    guess = input("give me your best guess! \n")
    if number == guess:
        print("you win the game")
        print("the number was",number)
        break
    else:
        print("Your guess isn't quite right, try again.\n")