""" Лабораторная работа № 3: Рекурсия """

# Вопрос 1
def sum(n):
    """Вычисляет сумму всех положительных целых от 1 до n включительно."""
    if n == 1:
        return 1
    else:
        return n + sum(n - 1)


# Подвопрос 2.1 (уже готов, оставляем как есть)
def sum_every_other_number(n):
    """Возвращает частичную сумму натуральных чисел до n включительно, в которую числа входят через одно."""
    if n == 0:
        return 0
    else:
        return n + sum_every_other_number(n - 2)


# Подвопрос 2.2 (ИСПРАВЛЕНО - добавил return)
def fibonacci(n):
    """Возвращает n-ое число Фибоначчи."""
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)  # был пропущен return!


# Подвопрос 2.3 (ИСПРАВЛЕНО - полностью переписал)
def even_digits(n):
    """Возвращает долю чётных цифр в числе n."""
    def helper(n):
        if n == 0:
            return 0, 0
        else:
            even, total = helper(n // 10)
            if (n % 10) % 2 == 0:
                even += 1
            return even, total + 1
    
    even, total = helper(n)
    if total == 0:
        return 0
    return even / total


# Вопрос 3
def hailstone(n):
    """Выводит последовательность чисел-градин. Возвращает кол-во элементов."""
    print(n)
    if n == 1:
        return 1
    else:
        if n % 2 == 0:
            return 1 + hailstone(n // 2)
        else:
            return 1 + hailstone(n * 3 + 1)


# Вопрос 4
def gcd(a, b):
    """Возвращает НОД для a и b. Использует рекурсию (алгоритм Евклида)."""
    if b == 0:
        return a
    else:
        return gcd(b, a % b)


# Вопрос 5
def paths(m, n):
    """Вычисляет количество путей из одного угла в другой на поле M на N."""
    if m == 1 or n == 1:
        return 1
    else:
        return paths(m - 1, n) + paths(m, n - 1)


# Вопрос 6
def print_move(origin, destination):
    """Печатает информацию о перемещении диска."""
    print("Перемещение диска со стержня", origin, "на стержень", destination)


def move_stack(n, start, end):
    """Выводит последовательность перемещений n дисков с начального стержня на конечный."""
    assert 1 <= start <= 3 and 1 <= end <= 3 and start != end, "Плохие аргументы"
    
    if n == 1:
        print_move(start, end)
    else:
        # Находим вспомогательный стержень (номер от 1 до 3, не start и не end)
        helper = 6 - start - end  # потому что 1+2+3=6
        move_stack(n - 1, start, helper)
        print_move(start, end)
        move_stack(n - 1, helper, end)  