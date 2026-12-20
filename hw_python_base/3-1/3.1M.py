number_quantity = int(input())
numbers = []

for i in range(number_quantity):
    numbers.append(int(input()))

degree = int(input())

for number in numbers:
    print(number ** degree)