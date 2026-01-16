# zavd 1

score = int(input("Введіть бал за іспит (0–100): "))

if score < 0 or score > 100:
    print("Помилка: бал має бути від 0 до 100")
elif score >= 90:
    print("Відмінно")
elif score >= 70:
    print("Добре")
elif score >= 50:
    print("Задовільно")
else:
    print("Незадовільно")

# zavd 2

salary = float(input("Введіть заробітну плату: "))
experience = float(input("Введіть стаж роботи (роки): "))

if experience < 1:
    print("Премія не передбачена")
elif experience < 3:
    print("Премія:", salary * 0.05)
elif experience < 5:
    print("Премія:", salary * 0.10)
else:
    print("Премія:", salary * 0.15)

# zavd 3

n = int(input("Введіть чотиризначне число: "))

a = n // 1000
b = (n // 100) % 10
c = (n // 10) % 10
d = n % 10

s = a + b + c + d

if s % 2 == 0:
    print("Сума цифр парна")
else:
    print("Сума цифр непарна")

# zavd 4

n = int(input("Введіть шестизначне число: "))

if n < 100000 or n > 999999:
    print("Помилка: число не шестизначне")
else:
    a = n // 100000
    b = (n // 10000) % 10
    c = (n // 1000) % 10
    d = (n // 100) % 10
    e = (n // 10) % 10
    f = n % 10

    if a + b + c == d + e + f:
        print("Щасливе число")
    else:
        print("Нещасливе число")

# zavd 5
        
n = int(input("Введіть шестизначне число: "))

if n < 100000 or n > 999999:
    print("Помилка: число не шестизначне")
else:
    a = n // 100000
    b = (n // 10000) % 10
    c = (n // 1000) % 10
    d = (n // 100) % 10
    e = (n // 10) % 10
    f = n % 10

    new_number = f * 100000 + e * 10000 + c * 1000 + d * 100 + b * 10 + a
    print(new_number)