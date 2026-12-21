# PROGRAMA QUE CALCULA FATORIAL DE UM NÚMERO!
num =int(input('Digite um número: '))
contador = 1
resultado = 1
while contador <= num:
    resultado = resultado * contador 
    contador = contador + 1 # Parte importante do codigo, pois sem ela ficaria em loop infinito!
print('O fatorial de {} é {}'.format(num, resultado))
