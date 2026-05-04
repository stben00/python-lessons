file = open ("less.py", "a")
print(file.read())

file = open("Ben_less11.py", "r+") #Открытие файла для чтение ----- w это опирация

# "r" - режим чтениеб, "w" - режим записи , "a" - режим добаление, "b"  - режим бинарного файла
# "r+" - режим чтение и записи , "w+" - режим записи  и чтение  , "a+" - режим добаление и  чтение , "b"  - режим бинарного файла

print(file.read())
print(file.readline()) # читает только первю строку
print(file.readlines())  # читает весь файл

for line in file:
   print(line)
file.close()

# Запись

file.write("Hello Python\n")
file.seek(0)
print(file.read())
file.close()


a = 5
b = 5
result  = a + b
file = open("result.txt", "w+", encoding="UTF-8")
file.write(f"Сумма двух чисел " + str(result))
file.seek(0)
print(file.read())
file.close()

with open ("result.txt", "a+", encoding="UTF-8") as file1:
    a = 5
    b = 5
    result  = a + b
    lee = open("result.txt", "w+", encoding="UTF-8")
    file.write(f"Сумма двух чисел " + str(result))
    file.seek(0)
    print(file.read())
    file.close()



a = 5
b = 5

result  = a + b

file = open("result.txt", "a+", encoding = "UTF-8")
file.write(f"Сумма двух чисел =  {result}")
print(file.read())
file.close()





