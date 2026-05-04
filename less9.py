# Инкапсуляция  - это принцеп OPP, который закрлючеться в скрытие внутреней реализации класса от внешнего мира
# и предоставление доступа к данным  и метдам класса только через определение интерфейса (методы )
#
# class Person:
#     def __init__(self,name):
#         self.__name = name
#
#     def get_name(self):
#         return self.__name
#
#
#
#
#
# p = Person ("Ben") #
# #p.name = "Ben " Изменеине классса на прямую, что может привести к ошибкам в программе
#
# print(p.get_name())
#
#
#
# class Balance:
#     def __init__(self,amount):
#         self.__amount = amount
#
#     def get_amount(self,balance):
#         self.__amount += balance
#         return self.__amount
#
#
# b = Balance(100)
# print(b.get_amount(50))
# from jedi.inference.utils import reraise_uncaught
#
#
# class User:
#     def __init__(self,user_name,password ):
#         self.user_name = user_name
#         self.__password = password
#
#
#     def check_password(self,user_login, password ):
#         return self.__password  == password  and self.user_name == user_login





# u = User("ben", "123")
# print(u.check_password("ben","123"))
#

# class Balance:
#     def __init__(self,amount):
#         self.__amount = amount
#
#     def get_amount(self,balance):
#         self.__amount += balance
#         return self.__amount
#
#
# b = Balance(100)
# print(b.get_amount(50))



# class Car:
#     def __init__(self,speed):
#         self.__speed = speed
#
#     def accelerate(self,all_speed ):
#         self.__speed += all_speed
#
#
#
#     def get_speed(self ):
#         return self.__speed
#
# car = Car(180)
# print(car.accelerate(20))
# print(car.get_speed())



# НАСЛЕДОВНИЕ - ЭТО ПРИЦЕПТ ООP, КОТОРЫЙ ПОЗВОЛЯЕТ СОЗДАВАТЬ НОВЫЙ КЛАСС НА ОСНОВЕ СУЩЕСТВУЕЩЕГО КЛАССА
# НАСЛЕДУЯ ЕГО СВОЙСТВ И МЕТОДЫ  А ТАКЖЕ СВОИ СОБСТВЕННЫЕ


# class Animal: #РОДИТЕЛЬСКИЙ КЛАСС
#     def speak (self):
#         return "голос животного"
#
# class Dog(Animal): # ДОЧЕРНИЙ КЛАССБ КОТОРЫЙ НАСЛЕДУЕТ СВОЙСТВА И МЕТОДЫ КЛАССА ANIMAL
#     pass
#
# dog = Dog() #ОБЬЕКТ КЛАССА Dog
# print(dog.speak())

#
# class Animal:
#     def __init__(self, name,age):
#         self.name = name
#         self.age = age
#
#     def speak(self):
#         return "Animal voice"
#
# class Dog(Animal):
#     def __init__(self,name,age,poroda):
#         super().__init__(name,age)
#         self.poroda = poroda
#
#
#     def speak (self):
#         return self.name,self.age,self.poroda
#
#     def ran(self):
#         return  'Собака бежит '
#
# dog = Dog("alfa",5, "gang")
# print(dog.speak())
# print(dog.ran())


# class Vehicle:
#     def __init__(self,brand):
#         self.brand = brand
#
#     def info(self):
#         return self.brand
#
#
# class Car(Vehicle):
#     def __init__(self,brand):
#         super().__init__(name,brand)
#
#
# c = Vehicle ("GG")
# c = Car("BMW")
# c = c.info()


class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def info(self):
        print( f"Name: ",self.name)
        print(f"salary: ", self.salary)


class Manager(Employee):
    def __init__(self,name,salary,department ):
        super().__init__(name,salary)
        self.department = department #Atrebut

    def info(self):
        super().info()
        print (f"department: ", self.department)



m1 = Manager("ben", 2000, 'IT')
m1.info()


