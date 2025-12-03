print('Welcome to the Magic Forest')
direction=input('Do u want to go north or south :')
if direction=='south':
    print('Game Over')
elif direction=='north':
    choice2=input('Do u want to crossthe river or follow the path :')
    if choice2=='cross the rive':
        print('Game Over')
    elif choice2=='follow the path':
        choice3=input('Do u want fairy,ogre or elf :')
        if choice3=='elf':
            print('You win')
        else:
            print('Game Over')
    else:
        print('Invalid Choice')
else:
    print('Invalid Choice')