# Contadores 
maior = woman = man = 0
while True:
    opcao = ' ' # Reinicia a váriavel da OPÇÃO!
    sexo = ' ' # Reinicia a váriavel do SEXO!
    print('='*20)
    print('CADASTRO DE PESSOAS')
    print('='*20)
    idade = int(input('Informe sua idade: '))
    while sexo not in ('M','F'):
        sexo = input('Informe seu sexo (M/F): ').upper()
    print('='*20)
    if idade >= 18:
        maior += 1
    if sexo == 'M':
        man += 1
    if idade <= 20 and sexo == 'F':
        woman += 1
    while opcao not in ('S','N'):
        opcao = input('Deseja continuar (S/N): ').upper()
    if opcao == 'N':
        break
print(f'''==== Fim Programa ====
=> Maiores que 18 anos: {maior}
=> Homens cadastrados: {man}
=> Mulheres com menos de 20 anos: {woman} ''')