age=int(input('Enter ur age'))
if age>=18:
    degree=input('Do you have degree (yes or no)')
    if degree=='yes':
        exp=int(input('Enter ur work experience :'))
        if exp>3:
            print('Highly Eligible')
        elif 3>exp>1:
            print('Eligible')
        else:
            print('Under Review')
    else:
        print('Not Eligible(No degree)')
else:
    print('Under age')