import itertools
import string


def имя_генератор(max_length):
    en_letters = string.ascii_letters
    ru_letters = 'абвгдезийклмнопрстуфхцчшщъыьюяАБВГДЕЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЮЯ'  # Русские буквы

    symbols = en_letters + ru_letters

    for length in range(1, max_length + 1):
        # Генерируем все комбинации заданной длины
        for name_tuple in itertools.product(symbols, repeat=length):
            yield ''.join(name_tuple)


# Пример использования генератора
max_length = 1  # Установите нужную максимальную длину имени
for имя in имя_генератор(max_length):
    print(имя)
