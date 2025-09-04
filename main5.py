# 1. Дан произвольный список. Представьте его в обратном порядке.
def reverse_list(lst):
    return lst[::-1]

# 2. Функция сортировки по убыванию абсолютного значения
def list_sort(lst):
    return sorted(lst, key=abs, reverse=True)

# 3. Функция, меняющая местами первый и последний элемент
def change(lst):
    if len(lst) >= 2:
        lst[0], lst[-1] = lst[-1], lst[0]
    return lst


# -------------------
# Пример работы
numbers = [3, -7, 1, -10, 5]

print("Исходный список:", numbers)
print("Обратный список:", reverse_list(numbers))
print("Сортировка по убыванию абсолютного значения:", list_sort(numbers))
print("После обмена первого и последнего:", change(numbers.copy()))