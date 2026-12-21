num = []
print('='*40)
for c in range(0, 5):
    num.append(int(input(f'Digite um número na posição {c}: ')))
    if c == 0:
        maior = menor = num[c]
    else:
        if num[c] > maior:
            maior = num[c]
        if num[c] < menor:
            menor = num[c]
print('='*40)
print(f'Os valores digitados: {num}')
print(f'O maior número é {maior} digitado nas posições', end='') 
for i, v in enumerate(num):
    if v == maior:
        print(f' {i}...', end='')
print()
print(f'O menor número é {menor} digitado nas posições', end='')
for i, v in enumerate(num):
    if v == menor:
        print(f' {i}...', end='')
print()
print('='*40)