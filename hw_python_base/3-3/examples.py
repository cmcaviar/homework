#https://contest.yandex.ru/tracks/python/collections-and-memory/list-comprehensions-and-python-memory-model

numbers = [1, 2, 3]
print(f"{numbers}, id = {id(numbers)}")
numbers = numbers + [4] # <- при операции присваивания выделяется новая область в памяти под объект
print(f"{numbers}, id = {id(numbers)}")

numbers = [1, 2, 3]
print(f"{numbers}, id = {id(numbers)}")
numbers[0] = 10 # <- при изменении содержимого существующего списка объект не пересоздается
numbers.append(4) # <- то же самое
print(f"{numbers}, id = {id(numbers)}")

from copy import deepcopy
numbers_copy = deepcopy(numbers)
print(f"Создали копию: {numbers_copy}, id = {id(numbers_copy)}") # <- глубокая копия объекта, новая ссылка и аллокация в памяти

numbers_copy_alt = [element for element in numbers]
print(f"Создали копию через срез: {numbers_copy_alt}, id = {id(numbers_copy_alt)}") # <- то же самое, но не очень красиво. имеет смысл при одновременном преобразовании элементов

