# Напишите генератор generate_random_name(), используя модуль random,
# который генерирует два слова из латинских букв от 1 до 15 символов, разделенных пробелами
# Например при исполнении следующего кода:
# gen = generate_random_name()
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
#
# Выводится:
# tahxmckzexgdyt ocapwy
# dxqebbukr jg
# aym jpvezfqexlv
# iuy qnikkgxvxfxtxv

import random
import string


# Здесь пишем код

def generate_random_name():
    letters_list = list(string.ascii_lowercase)  # Получаю список латинских символов (прописных)
    while True:
        words = []
        for el in range(2):
            length_word = random.randint(1, 15)
            random.shuffle(letters_list)
            word = ''
            for i in range(length_word):
                word += letters_list[i]
            words.append(word)
        yield words[0] + ' ' + words[1]

gen = generate_random_name()
print(next(gen))
print(next(gen))
print(next(gen))