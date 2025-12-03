Player1=input('Enter ur move')
Player2=input('Enter ur move')
if Player1==Player2:
    print('Draw')
elif Player1=='rock':
    if Player2=='scissor':
        print('Player1 wins')
    else:
        print('player2 wins')
elif Player1=='scissor':
    if Player2=='paper':
        print('Player1 wins')
    else:
        print('player2 wins')
elif Player1=='paper':
    if Player2=='rock':
        print('Player1 wins')
    else:
        print('player2 wins')
else:
    print('skill issue')