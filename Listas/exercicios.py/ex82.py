todos = []
pares = []
impares = []
while True:
    r = ' '
    todos.append(int(input('Digite um número: ')))
    while r not in 'SN':
        r = input('Deseja continuar? [S/N] ').upper()
    if r == 'N':
        break
for n in todos:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)
print('='*45)
print(f'A lista completa {todos}')
print(f'A lista de pares {pares}')
print(f'A lista de ímpares {impares}')
