# CAIXA ELETRÔNICO (BANCO DO BRASIL)!
ced50 = ced20 = ced10 = ced1 = 0
print('='*40)
print('{:^40}'.format('BANCO DO BRASIL'))
print('='*40)
valor = int(input('Qual valor você deseja sacar? '))
while True:
    if valor >= 50:
        ced50 = valor // 50 # Total de cédulas!
        valor = valor % 50
        print(f'Total de cédulas de 50: {ced50}')
    if valor >= 20:
        ced20 = valor // 20 # Total de cédulas!
        valor = valor % 20
        print(f'Total de cédulas de 20: {ced20}')
    if valor >= 10:
        ced10 = valor // 10 # Total de cédulas!
        valor = valor % 10
        print(f'Total de cédulas de 10: {ced10}')
    if valor >= 1:
        ced1 = valor // 1 # Total de cédulas!
        print(f'Total de cédulas de 1: {ced1}')
    break
print('='*40)
print('=> AGRADECEMOS A PREFERÊNCIA!')
print('='*40)