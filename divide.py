# https://share.google/aimode/qoQ79Qg4iC9qKeyVS

# # "Гошная" обработка ошибок
# def divide(a: float, b: float):
#     if b == 0:
#         return None, "Ошибка: деление на ноль"
    
#     return a / b, None


# # Вызов функции (множественное присваивание / распаковка):
# result, err = divide(10, 0)

# if err is not None:  # Аналог if err != nil
#     print(err)
# else:
#     print(f"Результат: {result}")


# «Питонический» способ обработать эту ошибку выглядит так:
def divide(a, b):
    # Настоящий Python сам выбросит ZeroDivisionError, если b == 0,
    # но мы можем выбросить свою ошибку явно через raise:
    if b == 0:
        raise ValueError("Деление на ноль недопустимо")
    return a / b

# Вызов в стиле Python:
try:
    result = divide(10, 0)
    print(result)
except ValueError as err:  # Ловим конкретную ошибку
    print(f"Произошла ошибка: {err}")
