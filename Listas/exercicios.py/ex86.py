matriz = [[0, 0, 0],[0, 0, 0],[0, 0, 0]]
for l in range(0, 3):
    for c in range(0, 3):
        matriz[l][c] = int(input(f'Digite o número [{l, c }]: '))
print('='*35)
for linha in matriz: # Resultado!
    for elemento in linha:
        print(f'[{elemento}]', end=' ') 
    print()