print('*** Repetición de un mensaje ***')
print('\n')
mensaje = input('Proporciona un mensaje a repetir: ')
print('\n')
numero_repeticiobes = int(input('Proporciona el número de repeticiones: '))

# Vamos a iterar sobre el rango de repeticiones.

for i in range(numero_repeticiobes):
    print(f' {i + 1} - {mensaje}')