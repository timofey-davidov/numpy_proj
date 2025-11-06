import numpy as np

print("Первый способ создания массивов - из обычного списка")
my_list = [1, 2, 3, 4, 5]
my_array = np.array(my_list, dtype=int) # dtype = тип данных внутри массива
print(my_array)     # [1 2 3 4 5]
print("")

print("Второй способ создания массивов")
zeroes_array = np.zeros(5)
ones_array = np.ones(5)
random_array = np.random.rand(5)
print(zeroes_array) # [0. 0. 0. 0. 0.]
print(ones_array)   # [1. 1. 1. 1. 1.]
print(random_array) # [0.94996052 0.50981303 0.09077755 0.48028231 0.71397131]
print("")

print("Пустой массив")
arr = np.empty(10)  # [0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
print(arr)
new_arr = np.empty(10, dtype=int)   # [0 0 0 0 0 0 0 0 0 0]
print(new_arr)
print("")

print("Массив произвольного размера")
arr = np.full((2,5), 9)
print(arr) # [[9 9 9 9 9][9 9 9 9 9]]
print("")

print("Третий способ создания массивов")
range_array = np.arange(1, 6) # Учаток от 1 до 6 НЕ включительно
linspace_array = np.linspace(1, 5, 5) # Участок от 1 до 5 включительно, разделенный на 5 одинаковых частей
print(range_array)      # [1 2 3 4 5]
print(linspace_array)   # [1. 2. 3. 4. 5.]
print("")

print("Четвертый способ создания массива")
user_array = np.array("0 2 4 6 8".split(" "), dtype=int) # Через разбиение строки методом split()
print(user_array)       # [0 2 4 6 8]
arr = np.fromstring("1,2,3,4,5", dtype=int, sep=",") # Через метод fromstring из строки
print(arr)              # [1 2 3 4 5]
print("")

print("Пятый способ создания массива")
a = np.array([1, 2, 3, 4])
b = np.zeros_like(a)
print(b)    # [0 0 0 0]
print("")

print("Округление массива")
data = np.linspace(1, 10, 9)
print(np.round(data, 4)) # [ 1.     2.125  3.25   4.375  5.5    6.625  7.75   8.875 10.   ]
print("")

print("Свойства объектов numpy")
data = "1,2,3,4,5"
a = np.fromstring(data, sep=",", dtyпpe=np.int32)
print(a)


