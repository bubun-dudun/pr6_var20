import numpy as np


def print_main_menu():
    print("\nГлавное меню:")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр созданного массива")
    print("4. Выполнение функций")
    print("5. Выход")



def print_creation_menu():
    print("Создание массива:")
    print("1. Вручную")
    print("2. Автоматически")
    print("3. Назад")



def print_functions_menu():
    print("\nФункции варианта 20:")
    print("a. Сумма элементов с обоими нечетными индексами (4)")
    print("b. Суммы элементов каждого столбца и строки (6)")
    print("c. Главная и побочная диагонали (7)")
    print("d. Номера строк с элементом 10 (16)")
    print("e. Удалить столбец с максимальным элементом (27)")
    print("f. Назад")



def main():
    rows, columns = 0, 0
    matrix = None

    while True:
        print_main_menu()
        choice = input("Выберите пункт: ")

        if choice == "1":
            try:
                rows = int(input("Введите количество строк: "))
                columns = int(input("Введите количество столбцов: "))
                if rows <= 0 or columns <= 0:
                    print("Размеры должны быть положительными.")
                    rows, columns = 0, 0
                else:
                    matrix = None
                    print(f"Размер установлен: {rows}x{columns}")
            except ValueError:
                print("Введите целые числа.")

        elif choice == "2":
            if rows == 0 or columns == 0:
                print("Сначала введите размер массива.")
                continue
            print_creation_menu()
            creation_choice = input("Выберите: ")
            if creation_choice == "1":
                matrix = np.zeros((rows, columns), dtype=int)
                for i in range(rows):
                    for j in range(columns):
                        while True:
                            try:
                                matrix[i, j] = int(input(f"Элемент [{i}][{j}]: "))
                                break
                            except ValueError:
                                print("Введите целое число.")
                print("Массив создан вручную.")
            elif creation_choice == "2":
                matrix = np.random.randint(0, 101, size=(rows, columns))
                print("Массив создан автоматически.")
            elif creation_choice == "3":
                continue
            else:
                print("Неверный выбор.")

        elif choice == "3":
            if matrix is None:
                print("Массив еще не создан.")
            else:
                print("Текущий массив:")
                print(matrix)

        elif choice == "4":
            if matrix is None:
                print("Сначала создайте массив.")
                continue
            while True:
                print_functions_menu()
                function_choice = input("Выберите функцию: ").lower()
                if function_choice == "a":
                    show_odd_index_sum(matrix)
                elif function_choice == "b":
                    show_row_and_column_sums(matrix)
                elif function_choice == "c":
                    show_diagonals(matrix)
                elif function_choice == "d":
                    show_rows_with_ten(matrix)
                elif function_choice == "e":
                    matrix = remove_max_column(matrix)
                    print("Массив обновлен.")
                elif function_choice == "f":
                    break
                else:
                    print("Неверный выбор.")

        elif choice == "5":
            print("Выход.")
            break
        else:
            print("Неверный пункт.")


def show_odd_index_sum(matrix):
    # Сумма элементов с обоими нечетными индексами (индексация с 0)
    total = 0
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            if i % 2 == 1 and j % 2 == 1:
                total += matrix[i, j]
    print(f"Сумма элементов с обоими нечетными индексами: {total}")


def show_row_and_column_sums(matrix):
    row_sums = np.sum(matrix, axis=1)
    col_sums = np.sum(matrix, axis=0)
    print("Суммы по строкам:", row_sums)
    print("Суммы по столбцам:", col_sums)


def show_diagonals(matrix):
    rows, columns = matrix.shape
    main_diagonal = [matrix[i, i] for i in range(min(rows, columns))]
    side_diagonal = [matrix[i, columns - 1 - i] for i in range(min(rows, columns))]
    print("Главная диагональ:", main_diagonal)
    print("Побочная диагональ:", side_diagonal)


def show_rows_with_ten(matrix):
    rows_with_10 = []
    for i in range(matrix.shape[0]):
        if 10 in matrix[i]:
            rows_with_10.append(i)
    if rows_with_10:
        print("Номера строк с элементом 10:", rows_with_10)
    else:
        print("Нет строк с элементом 10.")


def remove_max_column(matrix):
    max_value = np.max(matrix)
    # Найти первый столбец с максимальным элементом
    for j in range(matrix.shape[1]):
        if max_value in matrix[:, j]:
            new_matrix = np.delete(matrix, j, axis=1)
            print(f"Удален столбец {j} с максимальным элементом {max_value}")
            return new_matrix
    return matrix


if __name__ == "__main__":
    main()
