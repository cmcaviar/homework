count = 0
while (stra := input()) != "Приехали!":
    if "зайка" in stra:
        count += 1
print(count)