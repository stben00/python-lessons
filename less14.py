# from main2.math_utils import add,sub
#
# add(1,2)
# sub(3,3)


# from datetime import datetime
# now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
# print(now)



# import os
#
# print(os.getcwd()) # Получение текущей рабочей дирактории
# print(os.listdir())
# print(os.getpid())
# os.chdir()
# import random
# random.randint(1,10)
#
# while True:
#     r_n = int(input("Угадай число: "))
#     print(r_n)
#     if r_n == random.randint(1,10):
#         print("Угадал!")
#         break
#     else:
#         print("Нет!")



from my_pack import mat_uti
print(mat_uti.add(12,12))
print(mat_uti.add(5,5))