cadastro = []
dados = []
maior = menor = ''
while True:
    opcao = ' '
    # Estrutura de lista composta!
    dados.append(str(input('NOME: ').capitalize()))
    dados.append(float(input('PESO: ')))
    if len(cadastro) == 0:
        maior = menor = dados[1]
    else:
        if dados[1] > maior:
            maior = dados[1]
            maior_nome = dados[1]
        if dados[1] < menor:
            menor = dados[1]
    cadastro.append(dados[:])
    dados.clear()
    # Add or no!
    while opcao not in ('S','N'):
        opcao = input('Deseja continuar? [S/N] ').strip().upper()
    if opcao == 'N':
        break
print('-='*30)
print(f'Foram cadastradas {len(cadastro)} pessoas!') # Dá pra usar 'len' ou contadores!
print(f'O maior peso foi {maior}Kg. Peso de ',end='')
for c in cadastro:
    if c[1] == maior:
        print(f'{c[0]} ',end='')
print()
print(f'O menor peso foi {menor}Kg. Peso de ',end='')
for c in cadastro:
    if c[1] == menor:
        print(f'{c[0]} ',end='')
print()
print('=-'*30)