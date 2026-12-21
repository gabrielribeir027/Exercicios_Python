# Tabuada com (BREAK)!
while True:
    a = int(input('Quer ver tabuada de qual valor: '))
    if a < 0:
        print('PROGRAMA FINALIZADO!...')
        break
    for c in range(1,11):  
        print(f'{a} X {c} = {a*c}')