# Programa que calcula a sequência de Fibonacci
print('-='*15)
print('Sequência de Fibonacci')
print('-='*15)
numero = int(input('Digite um número para a sequência de Fibonacci: '))
contador = 0
a = 0
b = 1
print(a,'→',b, end=' → ',)
# ENQUANTO = vira um looping, todos as variaveis vão pegando o valor do proximo 
# e imprimindo mais um valor!
while contador < numero - 2:
    c = a + b
    a = b
    b = c
    contador += 1
    print(c, end=' → ')
print('FIM')
