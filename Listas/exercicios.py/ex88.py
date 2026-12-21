from random import randint
from time import sleep
print('='*40)
print('{:^40}'.format('JOGOS MEGA SENA'))
print('='*40)
sena = []
num = []
p = int(input('Quantos jogos quer que eu sorteie? '))
while p <= 0: # Condição de erro!
    p = int(input('ERRO! Quantos jogos quer que eu sorteie? '))
print('{:=^40}'.format(f' SORTEANDO {p} JOGOS! '))
while True: # Estrutura pra dar os jogos! Com proibição de números iguais!
    for c in range(p):
        while len(num) < 6:
            sorteio = randint(1, 60)
            if sorteio not in num:
                num.append(sorteio) 
        sena.append(num[:]) 
        num.clear()
    break

numerador = 1
for s in sena: # Estrutura pra mostrar!
    print(f'{numerador}º JOGO: ',end='')
    print(*s)
    sleep(1)
    numerador += 1
print('{:=^40}'.format(' BOA SORTE! '))
