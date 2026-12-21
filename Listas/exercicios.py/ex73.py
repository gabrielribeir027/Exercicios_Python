times = ('Flamengo','Palmeiras','Cruzeiro','Athletico-PR','Fluminense',
'Atlético-MG','Bahia','Santos','São Paulo','Red Bull Bragantino','Botafogo',
'Coritiba','Vasco','Vitória','Mirassol','Internacional','Grêmio','Corinthians',
'Remo','Chapecoense')
print('='*30)
print('{:^30}'.format('5° PRIMEIROS COLOCADOS!'))
for c in range(0,5):
    print(times[c])
print('='*30)
print('{:^30}'.format('4° ÚLTIMOS COLOCADOS!'))
for num in times[-4:]:
    print(num)
print('='*30)
print('{:^30}'.format('ORDEM ALFABÉTICA!'))
for time in sorted(times):
    print(time)
print('='*30)
print('{:^30}'.format('POSIÇÃO DA CHAPECOENSE!'))
print(f'A posição da Chapecoense é {times.index('Chapecoense')}')
print('='*30)