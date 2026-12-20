import numpy as np

def main():
    n, m = 0, 0
    arr = None

    while True:
        print("\nГлавное меню:")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = input("Выберите пункт: ")

        if choice == "1":
            try:
                n = int(input("Введите количество строк: "))
                m = int(input("Введите количество столбцов: "))
                if n <= 0 or m <= 0:
                    print("Размеры должны быть положительными.")
                    n, m = 0, 0
                else:
                    arr = None
                    print(f"Размер установлен: {n}x{m}")
            except ValueError:
                print("Введите целые числа.")

        elif choice == "2":
            if n == 0 or m == 0:
                print("Сначала введите размер массива.")
                continue
            print("Создание массива:")
            print("1. Вручную")
            print("2. Автоматически")
            print("3. Назад")
            sub = input("Выберите: ")
            if sub == "1":
                arr = np.zeros((n, m), dtype=int)
                for i in range(n):
                    for j in range(m):
                        while True:
                            try:
                                arr[i, j] = int(input(f"Элемент [{i}][{j}]: "))
                                break
                            except ValueError:
                                print("Введите целое число.")
                print("Массив создан вручную.")
            elif sub == "2":
                arr = np.random.randint(0, 101, size=(n, m))
                print("Массив создан автоматически.")
            elif sub == "3":
                continue
            else:
                print("Неверный выбор.")

        elif choice == "3":
            if arr is None:
                print("Массив еще не создан.")
            else:
                print("Текущий массив:")
                print(arr)

        elif choice == "4":
            if arr is None:
                print("Сначала создайте массив.")
                continue
            while True:
                print("\nФункции варианта 20:")
                print("a. Сумма элементов с обоими нечетными индексами (4)")
                print("b. Суммы элементов каждого столбца и строки (6)")
                print("c. Главная и побочная диагонали (7)")
                print("d. Номера строк с элементом 10 (16)")
                print("e. Удалить столбец с максимальным элементом (27)")
                print("f. Назад")
                fchoice = input("Выберите функцию: ").lower()
                if fchoice == "a":
                    show_odd_index_sum(arr)
                elif fchoice == "b":
                    show_row_and_column_sums(arr)
                elif fchoice == "c":
                    show_diagonals(arr)
                elif fchoice == "d":
                    show_rows_with_ten(arr)
                elif fchoice == "e":
                    arr = remove_max_column(arr)
                    print("Массив обновлен.")
                elif fchoice == "f":
                    break
                else:
                    print("Неверный выбор.")

        elif choice == "5":
            print("Выход.")
            break
        else:
            print("Неверный пункт.")

def show_odd_index_sum(arr):
    # Сумма элементов с обоими нечетными индексами (индексация с 0)
    total = 0
    for i in range(arr.shape[0]):
        for j in range(arr.shape[1]):
            if i % 2 == 1 and j % 2 == 1:
                total += arr[i, j]
    print(f"Сумма элементов с обоими нечетными индексами: {total}")

def show_row_and_column_sums(arr):
    row_sums = np.sum(arr, axis=1)
    col_sums = np.sum(arr, axis=0)
    print("Суммы по строкам:", row_sums)
    print("Суммы по столбцам:", col_sums)

def show_diagonals(arr):
    n, m = arr.shape
    main_diag = [arr[i, i] for i in range(min(n, m))]
    side_diag = [arr[i, m - 1 - i] for i in range(min(n, m))]
    print("Главная диагональ:", main_diag)
    print("Побочная диагональ:", side_diag)

def show_rows_with_ten(arr):
    rows_with_10 = []
    for i in range(arr.shape[0]):
        if 10 in arr[i]:
            rows_with_10.append(i)
    if rows_with_10:
        print("Номера строк с элементом 10:", rows_with_10)
    else:
        print("Нет строк с элементом 10.")

def remove_max_column(arr):
    max_val = np.max(arr)
    # Найти первый столбец с максимальным элементом
    for j in range(arr.shape[1]):
        if max_val in arr[:, j]:
            new_arr = np.delete(arr, j, axis=1)
            print(f"Удален столбец {j} с максимальным элементом {max_val}")
            return new_arr
    return arr

if __name__ == "__main__":
    main()
# Additional comments for functions
