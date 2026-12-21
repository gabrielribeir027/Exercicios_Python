lista = []
while True:
    r = ' '
    lista.append(int(input('Digite um número: ')))
    while r not in 'SN':
        r = input('Deseja continuar? [S/N] ').upper()
    if r == 'N':
        break
print('='*45)
if 5 in lista:
    print('• O valor 5 está na lista!')   
else:
    print('• O valor 5 não está na lista!') 
print(f'• O tamanho da lista é {len(lista)}')        
lista.sort(reverse=True)
print(f'• A ordem decrescente é {lista}')