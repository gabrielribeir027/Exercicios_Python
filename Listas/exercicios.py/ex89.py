print('='*40)
cadastro = []
while True:
    nome = str(input('Nome: ').capitalize())
    nota1 = float(input('Nota 1: '))
    nota2 = float(input('Nota 2: '))
    media = (nota1 + nota2) / 2
    cadastro.append([nome,[nota1, nota2], media])

    opcao = input('Quer continuar? [S/N] ').upper() # Continuar!
    while opcao not in 'SN':
        opcao = input('ERRO! Quer continuar? [S/N] ').upper()
    if opcao == 'N':
        break
print('='*40)
print(f'{'Nº':<5} {'NOME':<15} {'MÉDIA':>7}')
for i, l in enumerate(cadastro):
    print(f'{i:<5} {l[0]:<15} {l[2]:>5.1f}')
print('='*40)
p = ''
while p != 999: # Estrutura para encontrar o aluno!
    encontrado = False
    p = int(input('Quer que eu mostre a nota de qual aluno (999 p/ encerrar): '))
    for i, l in enumerate(cadastro):
        if p == i:
            print(f'Notas de {l[0]} são {l[1]}')
            encontrado = True
    if not encontrado:
        print('ALUNO NÃO ENCONTRADO')
    print('='*40)
print('PROGRAMA FINALIZADO...')
print('VOLTE SEMPRE!')