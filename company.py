unit=int(input('Enter the unit'))
if unit<100:
    cost=unit*5
    print(f'The total cost {cost}')
elif 100<unit<=300:
    cost=100*5+(unit-100)*8
    print(f'The total cost {cost}')
else:
    cost=100*5+200*8+(unit-300)*10
    print(f'The total cost {cost}')