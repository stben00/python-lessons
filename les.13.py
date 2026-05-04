
# try:
#     numbers = i(input("Enter number: "))
#     if numbers.upper() = "Ben":
#                 .lower()
#         print("Wellcome")
#     else:
#         print("Error")
#
# except (ValueError,TypeError)
#     print("Error invalid input")
# except ZeroDivisionError:
#     print("Please enter a valid number")
# except TypeError:
#     print("Error: Invalid input.Please enter a valid numbers")
# finally:
#     print("Конец программы ")






# Создали класс нашимы ошибками
# age = int(input("Enter age: "))
# class MyError(Exception):
#     pass
# def a():
#     if age < 0:
#         raise MyError("Age must greater than 0 ")
#     return age + 5
#

    # return - вернет значение из функции
    # raise - вызов исключение, которое может быть в блоке except


# try:
#     num = int(input())
# except ValueError:
#     print("Enter only number")
#
#
#
# try:
#     a = int(input("enter number "))
#     b = int(input("enter number "))
#       c = a / b

# except ZeroDivisionError:
#     print("You can't divide by zero.")


# try:
#     file = open("task.txt", "r", encoding="UTF-8") as file:
#
#     print(file.read())
# except FileNotFoundError:
#     print("Not found")
# finally:
#     print("Program is done")

class MyBadError(Exception):
    pass
price = int(input("Enter price: "))
try:
    if price < 0:
        raise MyBadError("Price can not negativ ")

except MyBadError as e :
    print(e)
