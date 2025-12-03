salary=int(input('Salary obtained'))
wrk_year=int(input('Years worked in the company'))
if wrk_year>10:
    inc=salary*10/100
    print(f'The salary is increased by {inc}')
elif 10>=wrk_year>=6:
    inc=salary*8/100
    print(f'The salary is increased by {inc}')
else:
    inc=salary*5/100
    print(f'The salary is increased by {inc}')