 # a = 10
 # b = 20
 # print(a+b)
 #
 # def имя фцкция():
 #    код

 # def
#  def main2():
#      print(5+5)
#
# main2()
# print("hello")
#


# def name():
#     print("Python")
#
# name()



# def numbers():
#     for i in range (1,4):
#         print(i)
#
# numbers()



# def cal():
#     for i in range (1,11):
#        print("2 *", i ,"=" ,2 * i)
#
# cal()


# ПАРАМЕТРЫ  И АРГУМЕНТЫ

#
# def name(student : str, score: int):
#     print(student, score )
#
# name("Ben", 20)


#
# def name(student: str, number: int):
#     print(f"My  name is {student}, it's my  {number}")
#
# name("ben", 793423012)


# def sum(sum1: int):
#     print(sum1 ** 2)
#
# sum(2)
#
#
#
# def a(f:int, sec:int): # ЭТО ПАРАМЕТР ФУНКЦИИ !
#     if f > sec:
#         print("Больше")
#     else:
#         print("Меньше")
#
# a()
#
#


# def b(age:int):
#
#     if age <= 18:
#         print("no")
#     else:
#         print("yes")
# b(int(input("Ваш возвраст : ")))
#

#
# def main2(x: int, y: int):
#     if x > y:
#         return x
#     else:
#         return y
# main2(x=int(input("  ")),y =  )

# def s(sum:int):
#     return sum ** 2
# s(sum= int(input("Число: ")))



def main(sum:int):
     if sum % 2 == 0:
         return True
    # else:
    #     print("Не четное ")
    # sum += 1

main(sum = int(input("Ведите число: ")))


# total = 0
#
# def main2(n):
#     for i in range (1, n +1 ):
#         total +=i
#         return total
# print(main2(5))