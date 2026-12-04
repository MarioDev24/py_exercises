singleton = 'hola',    # <-- nota la coma final
print(singleton)  # Esto imprimirá ('hola',)
print(len(singleton))  # Esto imprimirá 1, ya que es una tupla con un solo elemento
empty = ()  # Esto crea una tupla vacía
print(empty)  # Esto imprimirá ()

'''La declaración t = 12345, 54321, '¡hola!' es un ejemplo de empaquetamiento de tuplas: los valores 12345, 54321, y ¡hola! se agrupan juntos en una tupla.

Algunos otros métodos de lista también son aplicables a las tuplas.
Por ejemplo, podemos usar la función len() para obtener el número de elementos en una tupla, y podemos usar el operador in para verificar 
si un elemento está presente en la tupla.
'''
t = 12345, 54321, '¡hola!'
print(len(t))  # Esto imprimirá 3, ya que hay tres elementos en la tupla
print(12345 in t)  # Esto imprimirá True, ya que 12345 está presente en la tupla
print(54321 in t)  # Esto imprimirá True, ya que 54321 está presente en la tupla
print('¡adiós!' in t)  # Esto imprimirá False, ya que '¡adiós!' no está presente en la tupla

alphabet = ('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'ñ', 'o',
            'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z')

print(len(alphabet))  # Esto imprimirá 27, ya que hay 27 elementos en la tupla


my_tuple = 'fun_tuple',
print(my_tuple)  # Esto imprimirá ('fun_tuple',)
