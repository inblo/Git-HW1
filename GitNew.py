name = input("Введите Ваше имя: ")
surname = input("Введите Вашу фамилию: ")
yearsold = int(input("Сколько Вам лет: "))
if yearsold >= 35:
    print("Здравствуйте,", surname, name, ", в Ваши", yearsold, "лет, жизнь только начинается! Рады Вас приветствовать у нас!"  )
else:
    print("Здравствуйте,", surname, name, ", вам всего", yearsold, "лет! Вы еще очень молоды! Рады что Вы с нами!"  )

