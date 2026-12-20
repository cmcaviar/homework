sym_length = int(input())
header_quantity = int(input())

for i in range(header_quantity):
    header = str(input())
    if len(header) > sym_length:
        header = header[:sym_length - 3] + "..."
    print(header)