# Programa que calcula a PA mas com a diferença de poder pedir ao usuário quantos termos ele de seja!
pri_termo = int(input('Digite o primeiro TERMO da PA: '))
razao = int(input('Digite a RAZÃO da PA: '))
termos = int(input('Quantos termos você quer mostrar? '))
contador = 0
while contador < termos:
    print(pri_termo, end= '' )
    print(' → ' if contador < termos -1 else ' → PAUSA', end='')
    pri_termo = pri_termo + razao
    contador += 1
    if contador == termos: #
        print('\n \033[31mDIGITE 0 PARA ENCERRAR O PROGRAMA!\033[m')
        termos1 = int(input('Quantos termos a mais você quer mostrar? '))
        termos += termos1
        if termos1 == 0:
            print(f'\033[31mPROGRAMA FINALIZADO, COM {termos} TERMOS MOSTRADOS!\033[m')