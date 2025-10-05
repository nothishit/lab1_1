def gcd_classic(a, b):
    """
    Классический алгоритм Евклида через вычитание
    """
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a

# Пример использования
print(gcd_classic(48, 18))  # 6
print(gcd_classic(1071, 462))  # 21