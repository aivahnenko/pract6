karman = int(input('введите номер кармана '))

# Проверяем, что номер в допустимом диапазоне (0-36)
if 0 <= karman <= 36:

    # Карман 0 всегда зеленый
    if karman == 0:
        print('зеленый')

    # Диапазон 1-10
    elif (1 <= karman <= 10):
        if karman % 2 == 0:
            print('черный')
        else:
            print('красный')

    # Диапазон 11-18
    elif (11 <= karman <= 18):
        if karman % 2 == 0:
            print('красный')
        else:
            print('черный')

    # Диапазон 19-28
    elif (19 <= karman <= 28):
        if karman % 2 == 0:
            print('черный')
        else:
            print('красный')

    # Диапазон 29-36
    elif (29 <= karman <= 36):
        if karman % 2 == 0:
            print('красный')
        else:
            print('черный')

# Если номер вне диапазона 0-36
else:
    print('ошибка. введите число от 0 до 36')