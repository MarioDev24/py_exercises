print('*** Dibujar triángulo simétrico ***')


numero_filas = int(input('Pon el nº de filas desaedas: '))

 
for fila in range(1, numero_filas + 1):
    espacios = ' ' * (numero_filas - fila)
    asterisco = '*' * (2 * fila -1)
    print(f'{espacios}{asterisco}')