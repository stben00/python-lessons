## Классы символов
import re

from IPython.utils.importstring import import_item

# \d — цифра
# Пример: \d+ → "123"

# \D — не цифра
# Пример: \D+ → "abc"

# \w — буква, цифра или _
# Пример: \w+ → "hello_123"

# \W — не буква, не цифра, не _
# Пример: \W+ → "#@!"

# \s — пробел
# Пример: \s+ → "   "

# \S — не пробел
# Пример: \S+ → "text"


# Квантификаторы

# * — 0 или больше
# Пример: a* → "", "a", "aaa"

# + — 1 или больше
# Пример: a+ → "a", "aaa" (но не "")

# ? — 0 или 1 раз
# Пример: colou?r → "color", "colour"

# {n} — ровно n раз
# Пример: \d{3} → "123"

# {n,} — n и больше
# Пример: \d{2,} → "12", "123"

# {n,m} — от n до m раз
# Пример: \d{2,4} → "12", "123", "1234"




# import re
#
# text = "My numbers is 1234a123"
#
#
# print(re.findall(r"\D+", text))
# print(re.findall(r'\d+', text)) # все совпадения
# i = re.search(r"\d+", text)
# print(i.group())
# print(i.span())
# print(i.start())
# print(i.end())
# print(re.match(r"\d+", text))


# import re
#
# text = "My num is +456332434, call me"
# print(re.findall(r"\+\d+", text)) # только цифры и "+"
# print(re.findall(r"\w+", text)) # в виде списка
# print(re.findall(r"\W+", text))
# i = re.findall(r"\S+", text)
# for x in i:
#     print(x)

# print(i[2],i[3])


# Квантификатор

# text = "aaa aaa a b"
# print(re.findall(r'a*', text))
# print(re.findall(r'a+', text))

# text = "color colors colo"
# print(re.findall(r'col?', text))



# Пусть напишут regex для:
#  1. Все числа длиной 4
#  2. Все слова длиной 3–5
#  3. Все последовательности букв (минимум 2)

# text  =  "1 123 1234"
# print(re.findall(r"\d{2,3}", text))
# #
#
# i = " 1 21 123 213 2131"
# print(re.findall(r"\d{4}",i))


# x = "wor world worlds"
# print(re.findall(r"", x))
#
#
#
# text = "fpgmfdgp"
# print(re.findall(r"f.+p",text))
#
#
#
# text = "f.pgmfdgp"
# print(re.findall(r"f\..+p"))



# Пусть напишут regex для:
#  1. Все числа длиной 4
#  2. Все слова длиной 3–5
#  3. Все последовательности букв (минимум 2)


# text  =  "1 123 1234"
# print(re.findall(r"\d{2,3}", text))


# x = " My email is teat@test.com"
# print(re.findall(r"@", x))
# print(re.findall(r"\w+@\w+\.\w+"), x)



# x = "My post index is 02-455"
# print(re.findall(r"\d+-\d+", x))

#
# x = " My email is teat_@test.com"
# print(re.findall(r"[a-zA-Z-9._]+\.[a-zA-Z] +",x))


#!
# x = " My email is teat_@test.com"
# print(re.findall(r"\b[a-zA0-9Z] {3-4}\b",x))

#Найти все слова, которые:
# • состоят из маленьких букв и цифр
#• длиной от 3 до 6 символов

# w = "Benn bennn bennn Beeeen"
# print(re.findall(r"\b[a-z]{4,9}\b", w)) # {b}Цельное слово {0-9} нужно что бы вывело цифры с 0 - 9


