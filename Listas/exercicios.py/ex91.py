from random import randint
from time import sleep
dic = {}
lista = []
for c in range(1, 7):
    dic['jogador'] = (f'Jogador{c}')
    d = randint(1,6)
    dic[f'dado'] = d
    lista.append(dic.copy())
print('Os valores sorteados:')
for e in lista:
    print(f'O {e['jogador']} tirou {e['dado']}'.center(30))
    sleep(1)
print('Ranking dos Jogadores:')
for c in range(0, len(lista)): # Bubble Sort!
    for i in range(0, len(lista)-1):
        if lista[i]['dado'] < lista[i+1]['dado']:
             lista[i], lista[i + 1] = lista[i + 1], lista[i]
for e in lista:
    print(f'O {e['jogador']} tirou {e['dado']}'.center(30))
    sleep(1)