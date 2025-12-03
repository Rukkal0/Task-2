bike_cost=int(input('Enter the cost of the bike'))
if bike_cost>100000:
  tax=bike_cost*15/100
  print(f'road tax is{tax}')
elif bike_cost>50000 and bike_cost<=100000:
  tax=bike_cost*10/100
  print(f'road tax is {tax}')
else:
  tax=bike_cost*5/100
  print(f'road tax is {tax}')