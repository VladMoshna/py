#number = int(input("Введіть ціле число: "))

# скорочена форма if
#if number % 2 == 0: print(f"Число {number} парне.")

# 10 + 12 - бінарний оператор
# -(-10) - унарний

#print(f"Число {number} парне.") if number % 2 == 0 else print(f"Число {number} не парне")
'''num1 = 15
num2 = 15

print(f"Число {num1} більше") if num1 > num2 else print(f"Число {num2} більше") if num2 > num1 else print("==")

age = 18

if age < 18:
    pass
else:
    print("Можете голосувати")
'''
'''
day = int(input("Введите номер дня: "))

match day:
    case 1: print("Monday")
    case 2: print("Vtornik")
    case 3: print("Sreda")
    case 4: print("Chetverg")
    case 5: print("Pyatnica")
    case 6: print("Sybbota")
    case 7: print("Nedilya")
    case _: print("Nepravilnyi nomer dnya")
'''

'''
month = int(input("Введіть номер місяця: "))

match month:
    case 12 | 1 | 2: print("Зима")
    case 3 | 4 | 5: print("Весна")
    case 6 | 7 | 8: print("Літо")
    case 9 | 10 | 11: print("Осінь")
    case _: print("Некоректний номер місяця!")

day = int(input("Введите номер дня: "))

match day:
    case 1 | 2 | 3 | 4 | 5 if month == 1:
        print("Будній день в січні")
    case 6 | 7  if month == 1:
        print("Будній день в січні")
    case 1 | 2 | 3 | 4 | 5 if month == 2:
        print("Будній день в лютому")
    case 6 | 7  if month == 2:
        print("Будній день в лютому")
    case 1 | 2 | 3 | 4 | 5 if month == 3:
        print("Будній день в марті")
    case 6 | 7  if month == 3:
        print("Будній день в марті")
    case 1 | 2 | 3 | 4 | 5 if month == 4:
        print("Будній день в квітні")
    case 6 | 7  if month == 3:
        print("Будній день в квітні")
'''

num1 = float(input("Введіть перше число: "))
num2 = float(input("Введіть друге число: "))
action = input("Введіть знак операції: ")

match action:
    case "+": print(f"{num1} + {num2} = {num1 + num2}")
    case "-": print(f"{num1} - {num2} = {num1 - num2}")
    case "*": print(f"{num1} * {num2} = {num1 * num2}")
    case "/": 
        if num2 == 0:
            print("Неможна поділити на 0")
        else:
            print(f"{num1} / {num2} = {num1 / num2}")
    case "%": 
        if num2 == 0:
            print("Не можна знайти остачу від ділення на 0")
        else:
            print(f"{num1} % {num2} = {num1 % num2}")
    case "//":
        if num2 == 0:
            print("Не можна ділити на 0")
        else:
            print(f"{num1} // {num2} = {num1 // num2}")
    case "**": print(f"{num1} ** {num2} == {num1 ** num2}")
    case _: print("Немає такого оператора!")


'''
if day == 1:
    print("Monday")
elif day == 2:
    print("Vtornik")
elif day == 3:
    print("Sreda")
elif day == 4:
    print("Chetverg")
elif day == 5:
    print("Pyatnica")
elif day == 6:
    print("Sybbota")
elif day == 7:
    print("Nedilya")
else:
    print("Nepravilnyi nomer dnya")
'''
