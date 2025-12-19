def process_data(value):
    print(f"Обработка значения: {value}")
    # ОШИБКА: Теперь функция ломается при любом вызове
    raise Exception("Ошибка в модуле B: некорректная обработка данных")
    return value * 2
