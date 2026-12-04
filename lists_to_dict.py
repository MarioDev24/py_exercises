'''Hemos definido dos listas y un diccionario vacío para ti. Tu tarea es iterar sobre las listas usando un 
bucle for y agregar pares clave:valor de los elementos correspondientes de la lista 
(clave1: 100, clave2: 200, clave3: 300) al diccionario. La declaración for ya está escrita, 
solo necesitas escribir la asignación que ocurrirá para cada par clave:valor.'''

list_of_keys = ["key1", "key2", "key3"]
list_of_values = [100, 200, 300]

my_dict = {}
for x in range(len(list_of_keys)):
    my_dict[list_of_keys[x]] = list_of_values[x]

print(my_dict.items())

'''
Aquí tienes la solución al ejercicio, seguida de la explicación paso a paso:

```python
list_of_keys = ["key1", "key2", "key3"]
list_of_values = [100, 200, 300]

my_dict = {}
for x in range(len(list_of_keys)):
    # Asignamos el valor correspondiente a su clave en el diccionario
    my_dict[list_of_keys[x]] = list_of_values[x]

print(my_dict.items())

```

### Explicación Paso a Paso

Para entender lo que ocurre, vamos a desarmar el código línea por línea:

* **Preparando el terreno (`len` y `range`):** La función `len(list_of_keys)` evalúa 
cuántos elementos tiene tu lista, que en este caso son 3. Luego, la función `range(3)`
genera una secuencia de números que empieza en 0 y termina antes del 3 (es decir: 0, 1 y 2).


* **La variable de iteración (`x`):** El bucle `for` hace que la variable `x` tome cada uno 
de los valores generados por `range` de forma secuencial. Por lo tanto, el código dentro del bucle se ejecutará exactamente tres veces.


* **Accediendo a los elementos:** Al usar la misma variable `x` como índice para ambas listas
 (`list_of_keys[x]` y `list_of_values[x]`), logramos extraer elementos emparejados en cada vuelta del bucle.


* **Asignación al diccionario:** La sintaxis `diccionario[clave] = valor` crea un nuevo par en tu diccionario.

### El Bucle en Acción

Esto es exactamente lo que hace la computadora en cada vuelta:

1. **Primera iteración (`x = 0`):** Toma `list_of_keys[0]` ("key1") y `list_of_values[0]` (100). Ejecuta `my_dict["key1"] = 100`.
2. **Segunda iteración (`x = 1`):** Toma `list_of_keys[1]` ("key2") y `list_of_values[1]` (200). Ejecuta `my_dict["key2"] = 200`.
3. **Tercera iteración (`x = 2`):** Toma `list_of_keys[2]` ("key3") y `list_of_values[2]` (300). Ejecuta `my_dict["key3"] = 300`.

Al finalizar, el bucle se detiene porque ya no hay más números en la secuencia generada por `range`.'''

