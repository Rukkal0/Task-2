membership=(input('Is the user a member (true or false)'))
purchase=int(input('Enter the total cost'))
if purchase>1000 and membership=='true':
    discount =purchase-purchase*20/100
    print(f'The discounted is :{discount}')
elif purchase>100 and membership=='false':
    discount=purchase-purchase*10/100
    print(f'The discounted amount is :{discount}')
else:
    print('No discount')