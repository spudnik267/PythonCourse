import random

roll = random.randint(0, 6)

guess = int(input('Guess the dice roll:\n'))
if guess == roll:
    print('You guessed right!')
else:
    print('Wrong! They rolled a ' + str(roll))

print('The computer rolled a ' + str(roll))