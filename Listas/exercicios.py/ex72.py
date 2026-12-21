ext = ('zero','um','dois','três','quatro','cinco','seis','sete',
       'oito','nove','dez','onze','doze','treze','quatorze',
       'quinze','dezesseis','dezessete','dezoito','dezenove','vinte')
a = ' '
while True:
    opcao = ' '
    a = int(input('Digite um número entre 0 e 20: '))
    while a < 0 or a > 20:
        a = int(input('TENTE NOVAMENTE! Digite um número entre 0 e 20: '))
    print(f'O seu número escolhido foi {ext[a]}')
    while opcao not in 'SN':
        opcao = input('Deseja continuar? [S/N] ').upper()
    if opcao == 'N':
        print('PROGRAMA FINALIZADO...')
        break
 