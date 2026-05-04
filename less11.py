# class Wallet:
#     def __init__(self, money):
#         self.__money = money
#
#     def add(self,amount):
#         self.__money += amount
#         return "Balance:", self.__money
#
#
#
#     def spend(self,amount):
#         if self.__money >= amount:
#             self.__money -= amount
#
#
#
#         else:
#             return f"Accepted"
#
#
#
#
#     def get_money(self):
#         return f"Balance|", self.__money
#
#
# w = Wallet(2000)
# w.add(200)
# w.spend(100)
#
# print(w.get_money())
# #
# class Account:
#     def __init__(self, login,password):
#         self.login = login
#         self.__password = password
#
#
#     def check_password(self,pw):
#
#         if self.__password == pw:
#
#             return True
#         else:
#             return False
#
#
#     def set_password(self,new_pw):
#         self.new_pw = new_pw
#         return self.__password == new_pw
#
# a = Account("ben", 1234)
# print(a.check_password( 1000))
#
#


# class Appliance:
#     def __init__(self,brand):
#         self.brand = brand
#
#     def turn_on(self):
#         return "Device is on"
#
#
# class WashingMachine(Appliance):
#     def __init__(self, name):
#         super.__init__(brand,name)
#         self.name = name
#
#
#     def wash(self):
#         return "Washing clothes"
#
#
# a = Appliance("WSS")
# a.turn_on()
# print(a.brand)



# class Person:
#     def __init__(self,name):
#         self.name = name
#
#     def say_name(self):
#         return self.name
#
# class Warker(Person):
#     def __init__(self,name,job):
#         super().__init__(name)
#         self.job = job
#
#
# p = Warker("Ben","Developer")
# print(p.say_name())


#
# class Sport:
#     def __init__(self):
#         pass
#
#     def play(self):
#         return "Playing sport"
#
# class Football(Sport):
#     def play(self):
#         return "Play Football"
#
# class Tennis(Sport):
#     def play(self):
#         return "Playing tennis"
#
# sports = [Football(), Tennis()]
# for sport in sports:
#     print(sport.play())



# class Message:
#     def spend(self):
#         return "Sending message"



# ОБСТРАКЦИЯ - это принцып  ООП который заключаеться в выделении общих характерестик и поведения обьектов
# абстрактные класы


# from abc import ABC, abstractmethod
#
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
#
#     def perimetr(self):
#         pass
#
#     #decorator
# class Rectagle(Shape):
#     def __init__(self, width,height):
#         self.width = width
#         self.height = height
#
#     def area(self):
#         return self.width * self.height
#
# a = Rectagle(5,5)
# print(a.area())