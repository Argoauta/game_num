import random

ran_num = random.randint(1, 100)
while True:
    user_num = int(input("Попробуйте угодать загаданное число: "))

    if ran_num < user_num:
        print("Слишком много, попробуй еще раз")
    elif ran_num > user_num:
        print("Слишком мало, попробуй еще раз")
    elif ran_num == user_num:
        print("Вы угодали, поздравляем!")
        break
    else:
        print("error")