# cadena = input('Escribe una frase: ')
# while cadena != '':
#     cambios = 0
#     for i in range(1, len(cadena)):
#         if cadena[i] == ' ' and cadena[i - 1] != ' ':
#             cambios = cambios + 1

#     if cadena[-1] == ' ':
#         cambios = cambios - 1

#     palabras = cambios + 1
#     print('Palabras:', palabras)

#     cadena = input('Escribe una frase: ')

# hello_world = "Hello, World!"

# for character in hello_world:    # Print each character from hello_world
#     print(character)  # Print on the same line without a newline character

# length = 0      # Initialize length variable

# for character in hello_world:
#     length += 1     # Add 1 to the length on each iteration to count the characters

# for position, character in enumerate(hello_world):
#     print(position, character)  
# print(length)

# Imprimir la cantidad de vocales encontradas en la cadena
print('*** Ejercicio con for y len ***')
cadena = 'Hola Mundo'

# 1. Definimos las vocales que queremos buscar (mayúsculas y minúsculas)
vocales = 'aeiouAEIOU'

# 2. Creamos una variable acumuladora para llevar la cuenta
contador_vocales = 0

# 3. Recorremos carácter por carácter
# for i in cadena:
#     if i in vocales:  # Evaluamos si el carácter actual es una vocal
#         contador_vocales += 1  # Sumamos 1 al contador

# # 4. Imprimimos los resultados
# print('Longitud total de la cadena (len):', len(cadena))
# print('Cantidad de vocales encontradas:', contador_vocales)

# cadena = "Hola Mundo"
# for letra in cadena:
#     print(letra, end=" ")  # Imprime cada letra separada por un guion

# cadena = "Hola Mundo"
# print(cadena[0:4])  # Imprime la primera letra

frutas = ["manzana", "banana", "cereza"]
for fruta in frutas:
    if fruta == "banana":
        print(f"La {fruta} es una fruta tropical.")
    if fruta == "manzana":
        print(f"La {fruta} no es una fruta tropical.")
else:
    print(f"Todas son frutas deliciosas inclusive la {frutas[2]}...")
