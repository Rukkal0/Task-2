age=int(input('Enter ur age'))
membership=('If they have membership')
if age<12:
    print('The ticket is free')
    if 60>age>12 and membership=='true':
      print('The ticket cost is 150')
    else:
      print('The ticket cost is 200')
elif age>60 and age<=110:
    print('The ticket cost is 100')
else:
   print('You r too old')
