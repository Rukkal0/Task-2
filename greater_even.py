num1=int(input('Enter a number'))
num2=int(input('Enter a number'))
if num1>num2:
  print('num1 is greater')
elif num2>num1:
    print('num2 is greater')
elif num1==num2:
  if num1>0:
    print('positive')   
  elif num1<0:
     print('negative')
  else:
    print('zero')
