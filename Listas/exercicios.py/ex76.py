print('=' * 45)
print('\033[1m{:^45}'.format('LISTAGEM DE PREÇOS'))
print('=' * 45)
lista = ('Pão', 7.89,
         'Banana', 3.50,
         'Melão', 8.99,
         'Bolo',20,
         'Pastel',4.25,
         'Pão de queijo',12.32,
         'Bisnaguinha',14.5,
         'Hambúrguer',51.78)
for c in range(0,16): 
    if c % 2 == 0:
        print(f'{lista[c]:.<36}', end=' ')
    elif c % 2 != 0:
        print(f'R$ {lista[c]}\n', end = '')
print('='*45)