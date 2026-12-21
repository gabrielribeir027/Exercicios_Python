# Programa que calcula a PA(PROGRESSÃO ARITMÉTICA)
pri_termo = int(input('Digite o primeiro TERMO da PA: '))
razao = int(input('Digite a RAZÃO da PA: '))
termos = int(input('Quantos termos você quer mostrar? '))
contador = 0
while contador < termos: 
    print(pri_termo, end= '' )
    print(' → ' if contador < termos -1 else '', end='')
    pri_termo = pri_termo + razao
    contador += 1 # Parte importante (LOOP)
