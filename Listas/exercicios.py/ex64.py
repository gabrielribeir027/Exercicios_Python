# Vai ler vários números e só vai parar quando digitar 999!
soma = num = qtd = 0
print("A CONDIÇÃO DE PARADA É 999!")
while num != 999:
    num = int(input('Digite um número: '))
    if num != 999:
        soma = soma + num
        qtd = qtd + 1
print('Foram digitados {} números e a soma destes números é {}'.format(qtd,soma)) 