n1 = int(input('Digite o primeiro número: '))
n2 = int(input('Digite o segundo número: '))
acabar = False
while not acabar:
    print(''' OPÇÕES:
[1] - SOMAR
[2] - MULTIPLICAR
[3] - MAIOR
[4] - NOVOS NÚMEROS 
[5] - SAIR ''')
    opcao = int(input('Escolha uma opção: '))
    if opcao == 1:
        soma = n1 + n2
        print('A soma entre {} e {} é {}'.format(n1,n2,soma))
    elif opcao == 2:
        mult = n1 * n2
        print('A multiplicação entre {} e {} é {}'.format(n1,n2,mult))
    elif opcao == 3:
        if n1 > n2:
            print('O maior número é {}.'.format(n1))
        elif n1 == n2:
            print('Os números são iguais.')
        else:
            print('O maior número é {}.'.format(n2))
    elif opcao == 4:
        print('Informe os novos números!')
        n1 = int(input(('Digite um novo 1° número: ')))
        n2 = int(input(('Digite um novo 2° número: ')))
    elif opcao == 5:
        print('Saindo do programa...')
        acabar = True
    else:
        print('Opção invalida! Tente novamente.')