squares = [1, 4, 9, 16, 25]

print(squares[1:4])

cubes = [1, 8, 27, 65, 125]
cubes[3] = 64
print(cubes)

squares = [1, 4, 9, 16, 25]
squares.append(6**2)
print(squares)

fruits = ['orange', 'apple', 'pear', 'banana', 'kiwi', 'apple', 'banana']
fruits.count('apple')

print(fruits.count('apple'))

fruits.append('grape')
print(fruits)

animals = ["elephant", "lion", "tiger", "giraffe"]
animals += ["monkey", "dog"]    # Add two items to the list
print(animals)

animals.append("dino")   # Add one more item to the list using append() method
animals[6] = "dinosaur"   # Change the last item in the list
print(animals)

animals[:] = []
print(animals)

nested_list = [[1, 2, 3], [4, 5], 6]
print (nested_list[1])
print(nested_list[2])
print(nested_list[0][1])