import itertools
import string


def name_generator(max_length):
    en_letters = string.ascii_letters
    ru_letters = 'абвгдезийклмнопрстуфхцчшщъыьюяАБВГДЕЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЮЯ'  # Русские буквы

    symbols = en_letters + ru_letters

    for length in range(1, max_length + 1):
        # Генерируем все комбинации заданной длины
        for name_tuple in itertools.product(symbols, repeat=length):
            yield ''.join(name_tuple)


# Пример использования генератора
max_length = 2  # Установите нужную максимальную длину имени
for name in name_generator(max_length):
    print(name, end=' ')
