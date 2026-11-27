def input_int(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("ошибка: введите целое число.")


a = input_int("введите нижнюю границу: ")
b = input_int("введите верхнюю границу: ")
x = input_int("введите искомое число: ")

if a > b:
    print("ошибка: нижняя граница больше верхней.")
elif x < a or x > b:
    print("число не входит в диапазон.")
else:
    left = a
    right = b
    steps = 0

    while left <= right:
        mid = (left + right) // 2  
        steps += 1
        print("шаг", steps, ": left =", left, "right =", right, "mid =", mid)

        if mid == x:
            print("число найдено")
            break
        elif mid < x:
            print("ищем правее")
            left = mid + 1          
        else:
            print("ищем левее")
            right = mid - 1         

    print("число", x, "найдено за", steps, "шагов.")

    # теоретический максимум шагов
    n = b - a + 1
    maximum = 0
    while n > 0:
        n = n // 2                  
        maximum += 1

    print("теоретический максимум:", maximum, "шагов.")
