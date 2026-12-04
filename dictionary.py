'''Un diccionario es similar a una lista, excepto que accedes a sus valores buscando una clave en lugar de un índice. 
Una clave puede ser de cualquier tipo inmutable. Las cadenas y los números siempre pueden ser claves; las tuplas pueden 
ser usadas como claves si solo contienen objetos inmutables. No puedes usar listas como claves.

Piensa en un diccionario como un conjunto de pares clave: valor, con el requisito de que las claves sean únicas dentro
de un diccionario. Los diccionarios están encerrados en llaves, por ejemplo, dct = {'clave1' : "valor1", 'clave2' : "valor2"}. Un par de llaves crea un diccionario vacío: {}.

Un diccionario también puede ser creado con el constructor dict:

a = dict(uno=1, dos=2, tres=3)
b = {'uno': 1, 'dos': 2, 'tres': 3}
c = dict([('dos', 2), ('uno', 1), ('tres', 3)])
print(a == b == c)
Verdadero
Puedes acceder a un valor en un diccionario de manera similar a cómo accederías a un valor en una lista, pero utilizando una clave en lugar de un índice. 
Por ejemplo, para acceder al valor asociado con la clave 'uno' en el diccionario a, usarías a['uno'], lo que devolvería 1.'''

a = dict(uno=1, dos=2, tres=3)
b = {'uno': 1, 'dos': 2, 'tres': 3}
c = dict([('dos', 2), ('uno', 1), ('tres', 3)])
print(a == b == c)

print("*************************************************")

phone_book = {"John": 123, "Jane": 234, "Gerard": 345}
print(phone_book)

# Add a new item to the dictionary.
phone_book["Jill"] = 345
print(phone_book)

# Remove a key-value pair from phone_book.
del phone_book["John"]

phone_book["Jared"] = 570 # Add Jared's number to the phone book

del phone_book["Gerard"] # Remove Gerard's number from the phone book

print(phone_book)
print(phone_book["Jane"])