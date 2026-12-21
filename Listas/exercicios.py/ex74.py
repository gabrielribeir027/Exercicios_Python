from random import randint 
num = (randint(1,10), randint(1,10), randint(1,10), 
       randint(1,10), randint(1,10))
print(f'Os números escolhidos foram: ', end = '')
for n in num:
    print(f'{n} ', end = '')
print(f'\n=> O maior número é {max(num)}')
print(f'=> O menor número é {min(num)}')
