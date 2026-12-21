print('='*48)
palavras = ('programador','tênis',
            'bolinha','computador','guanabara',
            )
for palavra in palavras:
    existe_vogal = False 
    vogais = ''   
    for letra in palavra:
        if letra in 'aeêiou':
            existe_vogal = True 
            vogais += letra + ' '
    if existe_vogal:
        print(f'A palavra {palavra.upper()} existem as vogais: {vogais}')
    else:
        print(f'A palavra {palavra} não tem vogal!')
print('='*48)