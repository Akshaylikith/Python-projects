import random
Number_Guess=random.randint(1,100)
while True:
    try: 
     guess=int(input('Enter a number from 1 to 100:'))
     if guess<Number_Guess:
      print('To Low')
     elif guess>Number_Guess:
      print('To High')
     else:
      print('Congrajulation You Won!!!')
      break

    except ValueError:
     print('Please enter an integer value')

