'''Ejercicio Contador de Vocales en Python
Escribe un programa que declare una variable llamada cadena con el valor de "Hola Mundo".

Posteriormente usando un ciclo for, debe contar la cantidad de vocales presentes en la cadena y finalmente imprimir la cantidad de 
vocales encontradas (solo el número con la cantidad de vocales encontradas es el que se debe imprimir).

Nota: La salida del programa debe ser idéntico al solicitado, no agregar espacios, textos o saltos de línea innecesarios, 
de lo contrario la prueba a ejecutar podría fallar.
'''

print('*** Contador de vocales con for y len ***')

cadena = 'Hola Mundo'
vocales ='aeiouAEIOU'
contador_vocales = 0

for i in cadena:
    if i in vocales:
        contador_vocales += 1
        
print('Longitud total (len):', len(cadena))
print('Cantidad de vocales:', contador_vocales)