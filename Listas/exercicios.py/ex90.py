lista = []
dados = {}
dados['Nome'] = str(input('Nome: '))
dados['Média'] = float(input(f'Média de {dados["Nome"]}: '))
if dados['Média'] >= 7:
    dados['Situação'] = 'APROVADO'
elif 5 <= dados['Média'] < 7:
    dados['Situação'] = 'RECUPERAÇÃO'
else:
    dados['Situação'] = 'REPROVADO'
lista.append(dados.copy())
print('='*40)
for e in lista:
    for k, v in e.items():
        print(f'- {k} é igual a {v}')
print('='*40)
    