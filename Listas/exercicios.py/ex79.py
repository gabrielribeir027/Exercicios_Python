lista = []
cont = 1
while True:
    opcao = ' '
    existe = False
    print('='*40)
    n = int(input(f'Digite o {cont}° número: '))
    if cont == 1:
        lista.append(n)
        print('NÚMERO ADICIONADO!')
        print('='*40)
    else:
        for c in lista:
            if n == c:
                existe = False
                print('NÚMERO NÃO ADICIONADO')
                print('='*40)
                cont -= 1
                break
            else:
                existe = True
    if existe:
        lista.append(n)
        print('NÚMERO ADICIONADO!')
        print('='*40)
    cont += 1
    while opcao not in 'SN':
        opcao = str(input('Deseja continuar? [S/N] ')).upper()
    if opcao == 'N':
        break
print('='*40)
lista.sort()
print(f'Os números da lista foram: ', end='')
for c in lista:
    print(c, end=' ')
print()
print('='*40)