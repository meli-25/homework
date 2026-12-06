try:
    weight = float(input("Введдите вес в кг: "))
    height = float(input("Введите рост в см: "))
    
except ValueError:
    print("Пожалуйста, введите рост и вес числами!")
    
else:
    if weight <= 0 or height <= 0:
        print("Данные должны быть больше нуля")
    
    else:
        sum_1 = height / 100
        bmi = weight / (sum_1 ** 2)

        print(f"ИМТ: {bmi:.2f}")


        if bmi < 16:
            category = "Сильный дефицит веса"
        elif bmi < 18.5:
            category = "Недостаточный вес"
        elif bmi < 25:
            category = "Нормальный вес"
        elif bmi < 30:
            category = "Избыточный вес"
        elif bmi < 35:
            category = "Ожирение 1 степени"
        elif bmi < 40:
            category = "Ожирение 2 степени"
        else:
            category = "Ожирение 3 степени"
            
        print(f"Категория: {category}")