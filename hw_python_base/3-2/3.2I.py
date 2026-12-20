item_quantity_dict = {}

while (string := input()) != "":
    for item in string.split():
        if item not in item_quantity_dict:
            item_quantity_dict[item] = 1
        else:
            item_quantity_dict[item] += 1
for item, quantity in item_quantity_dict.items():
    print(f"{item} {quantity}")