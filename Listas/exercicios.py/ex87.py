matriz = [[0, 0, 0],[0, 0, 0],[0, 0, 0]]
soma = soma_3 = maior = 0
for l in range(0, 3):
    for c in range(0, 3):
        matriz[l][c] = int(input(f'Digite o número [{l, c }]: ')) 
print('='*35)
for linha in matriz:
    for elemento in linha:
        print(f'[{elemento}]', end=' ') 
    print()
print('='*35)
for linha in matriz:
    for coluna in linha:
        if coluna % 2 == 0:
            soma += coluna
print(f'• A soma de todos os valores pares: {soma}')
for c in range(0, 3):
    soma_3 += matriz[c][2]
    if c == 0: # Valor maior!
        maior = matriz[1][c]
    elif matriz[1][c] > maior:
        maior = matriz[1][c]   
print(f'• A soma dos valores da 3º coluna: {soma_3}')
print(f'• O maior valor da 2º linha: {maior}')