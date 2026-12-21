numeros = [[],[]]
aux = []
for c in range(1,8): # Perguntas dos números
    aux.append(int(input(f'Digite o {c}º número: ')))
for a in aux: 
    if a % 2 == 0:
        numeros[0].append(a) # [0] isso no começo já localiza pra onde colocar!
    else:
        numeros[1].append(a)
print('='*30)
numeros[0].sort()
numeros[1].sort()
print(f'Os números pares são: {numeros[0]}')
print(f'Os números impares são: {numeros[1]}')