# Обьектно - орентирование программироавние (OOП )



# name = "ben "  #ПЕРЕМЕНЫ!
# age = 20
# city = "warsaw"

# класс - это шаблон для созлание обьекта который определяет их устройства и
# Обьект - это экземпляр класса, который имеет свои собственные значение свойств и может вызывать методы класса.

#
# class Automobile:
#     pass
#
# a1 = Automobile () #ОБьект
# a2 = Automobile()

# class Automobile:
#     def __init__ (self):
#         pass
#
#     def main2(self):
#         pass
#
# a1 = Automobile () #ОБьект
# a1.marka = "BMW" #Атрибут  класса
# a1.moc = 150 #Атрибут класса
# print(a1.marka)  # Каждый обькект клсса имеет свои атрибуты, которые могут отличиться от других обьектов класса
# print(a1.moc)
#
#
# a2 = Automobile()
# a2.marka = "Mers"
# s2.moc = 200
#
# print(a2.marka)
# print((a2.moc))




# __init__ - это конструктор !

# class Car:
#     def __init__(self, name,years,moc):
#         self.name = name
#         self.years = years
#         self.moc = moc
#
# c1 = Car("Mers", 2025,188)
# print(c1.name)
#
#
#
# Мэтот - это функция которая определяет внутри класса и может быть вызвана на обьекте этого клсса>
# self - это ссылка на текущий клсса,  которая используеться для доступа к его атрибутам и методам


# class  Automobile:
#     def start (self):
#         print(f"Автомобиль Заведен, марки {self.name}. Ваша машина {self.years} года!")
#
# a1 = Automobile() # ОБЬЕКТ
# a1.name = "Bmw"
# a1.years =  2026
# a1.start()   # Вызов метода на обьект класса

# class Dog:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#
#     def bark(self):
#         print(f"{self.name} WWOW")
#
# d1 = Dog("TIKO", 8)
# d1.bark()



class Student:

    def __init__(self, name,age,course):
        self.name = name
        self.age = age
        self.course = course

    def info(self):
        print(f"Меня зовут { self.name}, мне {self.age} лет учусь {self.course} курсе")

    def next_course(self):
        self.course += 1

    def is_adult(self):
        return self.age >= 18







s1 = Student("Ben", 20, 4)
s1.info() # нужно постоянно запрашивать или точнее дай команду что бы понять
s1.next_course()
s1.info()



s2 = Student("Marat", 17, 1)
s2.next_course()
s2.info()
print(s1.is_adult())




students = [
    Student("Ben", 20, 4),
    Student("Alex", 21, 3),
    Student("John", 19, 2)
]

for s in students:
    s.info()