import random

#manual way 
#if you_choice=='r':
#    print('🪨')
# elif you_choice=='p':
 #    print('📄')
# elif you_choice=='s':
#     print('✂️')

# instead use Dictonaries
emojis={'r':'🪨','p':'📄','s':'✂️'}
choices=('r','p','s')
while True:
    you_choice=input('Rock ,Paper,Scissor (r,p,s): ').lower()
    if you_choice not in choices:
        print('please type correct value')
        continue
    computer_choice=random.choice(choices)

    print(f'You chose {emojis[you_choice]}')
    print(f'Computer chose {emojis[computer_choice]}')

    if you_choice == computer_choice:
        print('Tie!!!!!')
    elif ((you_choice=='r' and computer_choice=='s')or
    (you_choice=='s' and computer_choice=='p') or 
    (you_choice=='p' and computer_choice=='r')):
        print('You won ✌️')
    else:
        print('You loose')
    
    should_continue=input(' YOU  WANNA CONTINUE (y/n):').lower()
    if should_continue=='n':
        print('!!!!!!Thank YOU !!!!!')
    elif should_continue=='y':
        continue
    break



