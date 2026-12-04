from random import random  # Importing a pseudo-random number generator module

my_random_number = random() * 100



print(my_random_number if my_random_number > 50 else "Too small!")

print(f'El número es: {my_random_number}')