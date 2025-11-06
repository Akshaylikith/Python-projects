# simple dice game with rolling two dice game


import random
while True:
    choice=input('You roll a Dice (y/n)').lower()
    if choice =='y':
        dice1=random.randint(1,6)
        dice2=random.randint(1,6)
        print(f'{dice1},{dice2}')
    elif choice =='n':
        print('Thank for playing!')

    else:
        print('INVALID')
        break
        