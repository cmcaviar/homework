kids_quantity = int(input())
kid_meal_dict = {}
for i in range(kids_quantity):
    kid, *meal = input().split()
    kid_meal_dict[kid] = meal

kids_certain = []
meal = input()
for kid in kid_meal_dict:
    if meal in kid_meal_dict[kid]:
        kids_certain.append(kid)
if len(kids_certain) != 0:
    print(*sorted(kids_certain), sep='\n')
else:
    print("Таких нет")
