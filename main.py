import random

print("=== Игра: Угадай число ===")
print("Я загадал число от 1 до 100")

random_number = random.randint(1, 100)
attempts = 0

while True:
    try:
        user_number = int(input("\nВведите число: "))
        attempts += 1

        if user_number < 1 or user_number > 100:
            print("Введите число от 1 до 100!")
            continue

        if user_number > random_number:
            print("Слишком много, попробуйте еще раз")

        elif user_number < random_number:
            print("Слишком мало, попробуйте еще раз")

        else:
            print(f"\n🎉 Вы угадали число {random_number}!")
            print(f"Количество попыток: {attempts}")
            break

    except ValueError:
        print("Ошибка! Введите только число.")