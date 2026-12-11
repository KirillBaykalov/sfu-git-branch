from matrix import Matrix

matrix: Matrix = None


def main_menu():
    global matrix

    program_running = True
    while program_running:
        action = input("\n1. Ввод размера массива\n"
                    "2. Создание массива\n"
                    "3. Просмотр созданного массива\n"
                    "4. Выполнение функций\n"
                    "5. Выход\n"
                    "Выберите действие: ")

        match action:
            case "1":
                try:
                    width = int(input("Ширина двумерного массива: "))
                    height = int(input("Высота двумерного массива: "))
                    matrix = Matrix(width, height)
                except ValueError as e:
                    print(f"Ошибка: {e}")
            case "2":
                if matrix is None:
                    print("\nСначала укажите размеры массива")
                    continue
                create_menu()
            case "3":
                if matrix is None:
                    print("Сначала задайте размеры массива")
                    continue
                print(matrix)
            case "4":
                if matrix is None:
                    print("Сначала задайте размеры массива")
                    continue
                functions_menu()
            case "5":
                program_running = False
            case _:
                print("Введено некорректное действие")


def input_array():
    global matrix

    for line_index in range(matrix.height):
        for column_index in range(matrix.width):
            while True:
                try:
                    number = int(
                        input(
                            f"{line_index + 1} строчка, "
                            f"{column_index + 1} столбец | Число: "
                        )
                    )
                    matrix.set_number(line_index, column_index, number)
                    break
                except (ValueError, IndexError) as e:
                    print(f"Ошибка: {e}")


def create_menu():
    global matrix

    menu_choosing = True
    while menu_choosing:
        action = input("\nСоздание массива\n"
                       "1. Вручную\n"
                       "2. Автоматически\n"
                       "3. Назад\n"
                       "Выберите действие: ")

        match action:
            case "1":
                input_array()
                print("Массив заполнен")
            case "2":
                matrix.fill_random()
                print("Массив заполнен")
            case "3":
                menu_choosing = False
            case _:
                print("Введено некорректное действие")


def functions_menu():
    functions_choosing = True
    while functions_choosing:
        action = input("\nВыполнение функций\n"
                       "a. Функция 16\n"
                       "Вывести номера тех строк массива, в которых есть хотя "
                       "бы один элемент, равный 10.\n"
                       "b. Функция 18\n"
                       "Поменять местами первую и последнюю строку.\n"
                       "c. Функция 19\n"
                       "Поменять местами первый и последний столбец.\n"
                       "d. Функция 22\n"
                       "Найти сумму всех четных элементов двумерного массива "
                       "целых чисел.\n"
                       "e. Функция 28\n"
                       "Найти все неповторяющиеся элементы двумерного массива "
                       "целых чисел.\n"
                       "f. Назад\n"
                       "Выберите действие: ").lower()

        match action:
            case "a":
                result = matrix.function_16()
                if result:
                    print("Результат:", *result)
                else:
                    print("Нет строк, в которых хотя "
                          "бы один элемент равен 10.")
            case "b":
                matrix.function_18()
                print("Результат:")
                print(matrix)
            case "c":
                matrix.function_19()
                print("Результат:")
                print(matrix)
            case "d":
                print("Результат:", matrix.function_22())
            case "e":
                result = matrix.function_28()
                if result:
                    print("Уникальные числа:", *result)
                else:
                    print("Нет уникальных чисел")
            case "f":
                functions_choosing = False
            case _:
                print("Введено некорректное действие")
