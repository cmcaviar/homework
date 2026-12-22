#https://contest.yandex.ru/tracks/python/collections-and-memory/built-in-collection-tools

for index, value in enumerate("ABC", 1):
    print(index, value)
# Вывод:
# 1 A
# 2 B
# 3 C
# то же самое, что и этот пример. enumerate отдает вместе с элементом его порядковый номер (не чистый индекс, тк нумерация с 1)
string = "ABC"
for i in string:
    print(f"{string.index(i) + 1} {i}")


print(list(zip("ABC", [1, 2, 3]))) # <- позволяет в одну функцию объединить элементы коллекций, не расписывая двойной цикл
# Вывод:
# [('A', 1), ('B', 2), ('C', 3)]

print(n)