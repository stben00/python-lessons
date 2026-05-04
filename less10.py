# Полиморфизм - это принцип ООП, который позволяет использовать
# объекты разных классов через единый интерфейс, при этом каждый
# класс может реализовывать этот интерфейс по-своему.


# class Animal:
#     def __init__(self,name,age):
#         self.__name  = name
#         self.age = age
#
#     def vice(self):
#         return "the voice an animal "
#     def get_name(self):
#         return self.__name
#
# class Dog(Animal):
#     def __init__(self, name,age,poroda):
#         super().__init__(name,age)
#         self.poroda = poroda
#
#     def speak(self):
#         return self._Animal__name, self.age, self.poroda ## можно еще self.get_name(),
#
#     def rand__(self):
#         return "Dog is raning "
# a = Animal("rex", 2)
# print(a.get_name())
# print(a.age)
# print(a.vice())
# dog = Dog("Rex", 20,"Boldog")
# print(dog.speak())
#

#
# class Animal:
#     def __init__(self):
#         pass
#
#     def sound(self):
#         return "Some sound"
#
# class Cat(Animal):
#
#     def meow(self):
#         return "Meow"
#
# a = Animal()
# print(a.sound())
#
#
# c = Cat()
# print(c.meow())



#
# class Person:
#     def __init__(self, name):
#         self.name = name
#
#     def introduce(self):
#         return "My name is:", self.name
#
# class Student(Person):
#     def __init__(self, name, course ):
#         super().__init__(name)
#         self.course = course
#
#     def info(self):
#         return self.course
#
# p = Person("Ben")
# print(p.introduce())
# s = Student("Bekzat", 2)
# print(s.introduce())
# print(s.info())
#



 # 3. Класс Device → Phone
#
# Создать класс Device.
#
# Атрибут:
#  • brand
#
# Метод:
#  • info() — выводит бренд
#
# Создать класс Phone, который наследуется от Device.
#
# Добавить метод:
#  • call() — выводит "Calling..."

# class Device:
#     def __init__(self, brand):
#         self.brand = brand
#
#     def info(self):
#         return f"The brand |  {self.brand}"
#
# class Phone(Device):
#     def __init__(self, brand):
#         super().__init__(brand)
#
#     def call(self):
#         return f"SomeOne calling to u "
#
#
# d = Device("Samsung")
#
# print(d.info())
# print(d.brand)
#
# p = Phone("Apple")
# print(p.call())


# class Animal:
#     def speak(self):
#         return  f"голос животного"
#
# class Dog(Animal) :
#     def speak(self):
#         return  f"woow"
#
# class Cat(Animal):
#     def speak(self):
#         return  f"meow"
#
# animals = [Dog(),Cat()]
# for animal in animals:
#     print(animal.speak())





# class Employee:
#     def salary(self):
#         return f"5000"
#
# class Manager(Employee):
#     def salary(self):
#         return f"4000"
#
# class Developer:
#     def salary(self):
#         return f"3000"
#
# Employees = [Manager(),Developer()]
#
# for Employee in Employees:
#     print(Employee.salary())


class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, x,y):
        self.x = x
        self.y = y

    def area(self):
        return self.x * self.y

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * (self.radius ** 2)
r = Rectangle(4,2)
print(f"Rectangle area:", r.area())


c = Circle(3)
print("Circle area:", c.area())



