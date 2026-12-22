numbers_str = []

with open(input(), encoding="UTF-8") as file_in: # называй файл "numbers.txt"
    file = file_in.readlines()
for line in file:
    numbers_str += line.split()
numbers_list = [int(x) for x in numbers_str]

print(len(numbers_list))
print(len([number for number in numbers_list if number > 0]))
print(min(numbers_list))
print(max(numbers_list))
print(sum(numbers_list))

