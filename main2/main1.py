
from all_lesson.main2.operations import *


print("1. Сложение")
print("2. Вычитание")
print("3. Умножение")
print("4. Деление")

choice = input("Выберите операцию: ")

a = float(input("Введите первое число: "))
b = float(input("Введите второе число: "))


if choice == 1:
    print(add(a,b))

elif choice == 2:
    print(sub(a,b))

elif choice == 3:
    print(mul(a,b))

elif choice == 4:
    print(div(a,b))