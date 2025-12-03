age=int(input('Enter ur age :'))
gender=input('Enter ur sex :')
days=int(input('No of days worked :'))
if 30>age>=18 and gender=='male':
    wage=days*700
    print('Male wage')
elif 30>age>=18 and gender=='female':
    wage=days*750
    print('Female wage')
elif 40>=age>=30 and gender=='male':
    wage=days*800
    print('Males wage')
elif 40>age>=30 and gender=='female':
    wage=days*850
    print('Female wage')
else:
    print('invalid age')