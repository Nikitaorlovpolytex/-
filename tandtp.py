import random
import matplotlib.pyplot as plt
import numpy as np
import openpyxl
from math import log

# Функция для пузырьковой сортировки
def bubble_sort(arr):
    count_if = 0
    count_move = 0
    for i in range(len(arr) - 1):
        for j in range(len(arr) - i - 1):
            count_if += 1
            if arr[j] > arr[j + 1]:
                count_move += 1
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr, count_if, count_move

# Функция для сортировки вставками
def insertion_sort(arr):
    count_if = 0
    count_move = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            count_if += 1
            arr[j + 1] = arr[j]
            j -= 1
            count_move += 1
        arr[j + 1] = key
        if j >= 0:
            count_if += 1
    return arr, count_if, count_move

# Функция для эксперимента
def run_experiment(arr_sizes):
    # Создание файла Excel
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["Размер массива", "Метод", "Сравнений", "Перестановок", "Норм. сравнения", "Норм. перестановок", "Лог. сравнения", "Лог. перестановок"])
    
    # Переменные для графиков
    normalized_comparisons_bubble = []
    normalized_swaps_bubble = []
    normalized_comparisons_insertion = []
    normalized_swaps_insertion = []
    log_comparisons_bubble = []
    log_swaps_bubble = []
    log_comparisons_insertion = []
    log_swaps_insertion = []

    for idx, n in enumerate(arr_sizes, 1):
        arr = [random.randint(-100, 100) for _ in range(n)]
        
        print(f"{idx} исходный массив {arr}")
        print(f"количество символов - {n}")
        
        # Пузырьковая сортировка
        arr_bubble = arr[:]
        arr_bubble_sorted, count_if_bubble, count_move_bubble = bubble_sort(arr_bubble)
        normalized_bubble_if = count_if_bubble / n
        normalized_bubble_move = count_move_bubble / n
        log_bubble_if = log(count_if_bubble) if count_if_bubble > 0 else 0
        log_bubble_move = log(count_move_bubble) if count_move_bubble > 0 else 0

        # Сортировка вставками
        arr_insertion = arr[:]
        arr_insertion_sorted, count_if_insertion, count_move_insertion = insertion_sort(arr_insertion)
        normalized_insertion_if = count_if_insertion / n
        normalized_insertion_move = count_move_insertion / n
        log_insertion_if = log(count_if_insertion) if count_if_insertion > 0 else 0
        log_insertion_move = log(count_move_insertion) if count_move_insertion > 0 else 0
        
        print(f"Пузырьковая сортировка - {arr_bubble_sorted}")
        print(f"Сортировка вставкой - {arr_insertion_sorted}")
        
        # Добавляем данные в Excel
        ws.append([n, "Пузырьковая", count_if_bubble, count_move_bubble, normalized_bubble_if, normalized_bubble_move, log_bubble_if, log_bubble_move])
        ws.append([n, "Сортировка вставкой", count_if_insertion, count_move_insertion, normalized_insertion_if, normalized_insertion_move, log_insertion_if, log_insertion_move])
        
        # Сохраняем данные для графиков
        normalized_comparisons_bubble.append(normalized_bubble_if)
        normalized_swaps_bubble.append(normalized_bubble_move)
        normalized_comparisons_insertion.append(normalized_insertion_if)
        normalized_swaps_insertion.append(normalized_insertion_move)
        log_comparisons_bubble.append(log_bubble_if)
        log_swaps_bubble.append(log_bubble_move)
        log_comparisons_insertion.append(log_insertion_if)
        log_swaps_insertion.append(log_insertion_move)

        print("=" * 35)

    # Сохраняем файл Excel
    wb.save("experiment_results.xlsx")

    # Построение графиков
    fig, ax = plt.subplots(2, 1, figsize=(10, 12))
    
    # Графики нормированных значений
    ax[0].plot(arr_sizes, normalized_comparisons_bubble, label='Пузырьковая сортировка - сравнения', marker='o')
    ax[0].plot(arr_sizes, normalized_comparisons_insertion, label='Сортировка вставкой - сравнения', marker='o')
    ax[0].plot(arr_sizes, normalized_swaps_bubble, label='Пузырьковая сортировка - перестановки', marker='o')
    ax[0].plot(arr_sizes, normalized_swaps_insertion, label='Сортировка вставкой - перестановки', marker='o')
    ax[0].set_title('Нормированные значения: Сравнения и Перестановки')
    ax[0].set_xlabel('Размер массива')
    ax[0].set_ylabel('Нормированные значения')
    ax[0].legend()

    # Графики логарифмических значений
    ax[1].plot(arr_sizes, log_comparisons_bubble, label='Пузырьковая сортировка - сравнения', marker='o')
    ax[1].plot(arr_sizes, log_comparisons_insertion, label='Сортировка вставкой - сравнения', marker='o')
    ax[1].plot(arr_sizes, log_swaps_bubble, label='Пузырьковая сортировка - перестановки', marker='o')
    ax[1].plot(arr_sizes, log_swaps_insertion, label='Сортировка вставкой - перестановки', marker='o')
    ax[1].set_title('Логарифмические значения: Сравнения и Перестановки')
    ax[1].set_xlabel('Размер массива')
    ax[1].set_ylabel('Логарифм от значений')
    ax[1].legend()

    plt.tight_layout()
    plt.show()

# Размеры массивов
arr_sizes = [3]

# Запуск экспериментов
run_experiment(arr_sizes)
