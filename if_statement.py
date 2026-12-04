'''Las sentencias compuestas en Python contienen (grupos de) otras sentencias; afectan o controlan 
la ejecución de esas otras sentencias de alguna manera.

Quizás el tipo de sentencia más conocido es la sentencia if. La palabra clave if se utiliza para 
formar una sentencia condicional que ejecuta algún código especificado después de verificar si su 
expresión es True. Python utiliza la indentación para definir bloques de código

Un bloque de código comienza con indentación y termina con la primera línea sin indentar. La cantidad 
de indentación debe ser consistente en todo el bloque. Generalmente, se utilizan cuatro espacios en blanco 
o pestañas individuales para la indentación. Una indentación incorrecta resultará en un IndentationError.

Si sólo tienes una sentencia para ejecutar, puedes ponerla en la misma línea que la sentencia if.

if a > b: print("a es mayor que b")
'''

tasks = ["task1", "task2"]    # Create new list

# TODO: Write an if statement with a condition to check if the list `tasks` is not empty.
if tasks:
    print("Not an empty list!")

tasks.clear()  # Empty the list

# TODO: check if the list is empty now and print 'Now empty!' if so.
if not tasks:
    print("Now empty!")