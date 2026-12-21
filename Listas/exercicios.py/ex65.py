
num = cont = media = soma = maior = menor = 0
resp = 'S'
while resp in 'Ss':
    num = int(input('Digite um número: '))
    cont += 1
    # MAIOR & MENOR!
    if cont == 1:
        maior = num
        menor = num
    else: 
        if num > maior:
            maior = num
        if num < menor:
            menor = num      
    # SOMA PRA DEPOIS DAR A MÉDIA!
    soma += num
    media = soma/cont
    resp = str(input('Deseja continuar (S/N)? ')).upper()
print('A quantidade de números foi de {} e a média entre os números é {}, o maior é {}' \
', e o menor número é {}'.format(cont, media, maior, menor))