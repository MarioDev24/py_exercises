'''Las declaraciones elif y else complementan la declaración if. Puede haber cero o más partes elif, y la parte else es opcional. 
La palabra clave elif es una abreviatura de 'else if', y es útil para evitar excesiva indentación.

 Hint 1 
Una secuencia if … elif … elif … es un sustituto de las declaraciones switch o case encontradas en otros lenguajes, como Java.
En la ejecución condicional, solo una de las suites es seleccionada al evaluar las expresiones una por una hasta que se encuentra 
una que sea True. Entonces esa suite se ejecuta y ninguna otra parte de la declaración if es evaluada. Si todas las expresiones son falsas, la suite de la cláusula else, si está presente, se ejecuta.

a = 200
b = 33
if b > a:
  print("b es mayor que a")
elif a == b:
  print("a y b son iguales")
else:
  print("a es mayor que b")
a es mayor que b
Detalles
Una simple declaración if-else también puede ajustarse en una línea de código, tal como hemos mostrado en la tarea anterior. Por ejemplo,

if a > b:
    a += 1
else: 
    a -= 1
puede ser escrita como

a += 1 if a > b else a -= 1
Para obtener información más estructurada y detallada, puedes consultar esta y esta páginas de la base de conocimientos de Hyperskill.
'''

x = 28

if x < 0:
    print('x < 0')                     # Executes only if x < 0
elif x == 0:
    print('x is zero')                 # If it's not true that x < 0, check if x == 0
elif x == 1:
    print('x == 1')                    # If it's not true that x < 0 and x != 0, check if x == 1
else:
    print('none of the above is true')

name = "John"

# TODO: check if name is equal to "John"
if name == "John":
    print("True")
# TODO: otherwise...
else:
    print("False")

    