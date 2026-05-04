import unittest
from os import supports_fd


#asserEqual (a,b ) , c - сравнение результатов
#asserTrue (x) - проверка на истинность
#asserFalse () проверка на ложность
#asserIn - проверка на вложение элемента a в коллекцию b




# def divide(a,b):
#     return a / b
#
# class TestMath(unittest.TestCase):
#     def test_divide(self):
#         self.assertEqual(divide(4,2),2 )
#
#
#     def test_divide_zero(self):
#         self.assertEqual(divide(5,0),1)
#
#         with self.assertRaises(ZeroDivisionError):
#             divide(5,1)


# def divide(a,b):
#     return a > b
# def spisok():
#     return ["ben", "bennn", "benito"]
#
# class TestMath(unittest.TestCase):
#     def test_true(self):
#         self.assertTrue(divide(4,2))
#
#
#     def test_false(self):
#         self.assertFalse(divide(5,8))
#
#
#     def test_in(self):
#         self.assertIn("ben", spisok())
#




# Функция проверки положительного числа
# Написать тесты:
#  • проверить, что 5 → True
#  • проверить, что -3 → False
#
# Использовать assertTrue и assertFalse.



def add(a,b):
    return a < b

def spisok():

    return ["ben","beka","beko"]

class TestMath(unittest.TestCase):
    def test_true(self):
        self.assertTrue(add(5,10))

    def test_false(self):
        self.assertFalse(add(-3,-5))


    def test_in(self):
        self.assertIn("ben",spisok())

    def test_not_in(self):
        self.assertNotIn("Bek",spisok())