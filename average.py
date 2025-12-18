def average(arr):
    if len(arr) == 0:
        return 0.0
    return sum(arr) / len(arr)


user_input = input("Введите числа через пробел: ").strip()

if user_input == "":
    numbers = []
else:
    numbers = list(map(float, user_input.split()))

print("Среднее арифметическое:", average(numbers))