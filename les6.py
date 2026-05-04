# def  add(a,b):
#     return a + b
from jedi.file_io import FolderIO

# add = lambda a,b: a+ b  #LAMBDA - анониманая функция
# # Lambda Параметры: выражение
# print(add(3,5))
#
#
# b = lambda c,g: c +g
# print(b(55,55))


#1.  Создать lambda, которая проверяет, больше ли число 10.
  #2.  Создать lambda, которая складывает три числа.


# max_num = lambda a,b: a if a>b else b
# print(max_num(56,89))
#
#
#
# max_num = lambda a,b:a if a > b else (b if b > a else)
# print(max_num(56,89))

# check = lambda a,b= 10: a if a > b else b
# print(check(5))
#
# p = lambda c,b,d: c + b + d
# print(p(34,34,34))

#
# numbers  = [1,2,"3", True, 5] # Список
# print(numbers[3])
# print(numbers[-1])
#
# numbers [3]  = False
# print(numbers[3])
#
# numbers.append(5)
# print(numbers)
#
# numbers.insert(2,"Hello")
# print(numbers)
#
# numbers.remove("3")
# print(numbers)
#
# for i in numbers:
#     numbers.remove("Hello")
#     print(numbers




#1.  Создать список из 5 чисел и вывести их сумму.
  # 2.  Найти максимальное число в списке.
  # 3.  Посчитать количество чётных чисел.
  # 4.  Удалить элемент по значению.
  # 5.  Отсортировать список.


# i = 0
# numbers = [23,34,34,34,34]
# print(i + numbers)
#
#
# secret_password = 123
# attempts = 0
# max_attempts = 3
#
# while attempts < max_attempts:
#     try:
#         password = int(input("Enter: "))
#         if password == max_attempts:
#             print("WEll")
#             break
#         else:
#             print("Invalid password !")
#             attempts += 1
#
#     except ValueError:
#         print("Enter only numbers !")
#         attempts += 1





# 1. Список (list) - Изменяемая коллекция, которая хранит упорядоченные элементы .
# Элементы могут  быть разных типов .

# 2. Кортеж (tuple) - неизменяемая коллекция, которая хранит упорядоченные уникальные элементы.
# Элементы могут быть разных типов .

# 3. Множество (set) - изменяемая коллекция, которая хранит неупорядоченные уникальные элементы.
# 4 Словарь (dict) - изменяемая коллекция, которая хранит неупорядоченные пары ключ - значение .
# Ключи должны быть уникальными и неизменяемыми, а значение могут быть разных типов данных.






#1.  Создать список из 5 чисел и вывести их сумму.
  # 2.  Найти максимальное число в списке.
  # 3.  Посчитать количество чётных чисел.
  # 4.  Удалить элемент по значению.
  # 5.  Отсортировать список.

#
#
# numbers = [23,30,32,34,39]
# print(max(numbers))
# print(len(numbers))
#
#
#

# result = (lambda x,y:x *y)(
#     int(input("Введи первое число: ")),  int(input("Введите второе число: "))
# )
# print(result)

# a = (lambda x, y = 5:x * y) (
#     int(input("Введите первое число: "))
#
# )
# print(a)



# first_number = int(input("Введите номер:  "))
# check = lambda x: True if 10<= x <= 20 else False
# print(check(first_number))


# second_number = int(input("F: "))
# check = lambda x: "скидка" if 18<= x <=25 else 'Без скидки '
# print(check(second_number))

#
#
# length = lambda s: len(s)
# while True:
#     text = input("Введите слово:  (Если хотите выйти просто напишите { exit}):    ")
#     if text.lower() == "exit":
#         break
#     print("Длинна строки : ", length(text))


# num = [1,2,3,4,5]
# count = 0
# for i in num:
#     if i % 2 == 0:
#
#         count +=1
#
# print(count)

# num = [4,2,5,1,3]
# print(num.sort())


