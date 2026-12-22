def take_small(money):
    lil_money = [coins for coins in money if coins < 100]
    return lil_money

if __name__ == '__main__':
    take_small([1, 5, 200, 0.5, 0.05, 10, 25, 1000, 5000,
                1, 2, 100, 0.1, 5, 2000, 0.01])  # Проверка работы функции