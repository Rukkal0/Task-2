num=int(input('Enter a number'))
if num>0:
    print('positive')
    if num%2==0:
        print('the number is even')
    else:
        print('the number is odd')
    
elif num<0:
   print('negative')
else:
    print('zero')
