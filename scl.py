clsa=int(input('Number of students'))
clsb=int(input('Number of students'))
clsc=int(input('Number of students'))
sum=clsa+clsb+clsc
if sum%2==0:
    desk=sum/2
    print(f'The total desk is {desk}')
elif sum%2!=0:
    desk=sum/2+1
    print(f'The total desk is {int(desk)}')