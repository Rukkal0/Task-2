print('Welcome to the Haunted House')
direction=input('Do u want to go upstairs or downstairs :')
if direction=='downstairs':
    print('Game Over')
elif direction=='upstairs':
    choice2=input('Do u want to stay outside or enter the room :')
    if choice2=='enter the room':
        print('Game Over')
    elif choice2=='stay outside':
        choice3=input('Do u want ghost,werewolf or vampire :')
        if choice3=='werewolf':
            print('You win')
        else:
            print('Game Over')
    else:
        print('Invalid Choice')
else:
    print('Invalid Choice')