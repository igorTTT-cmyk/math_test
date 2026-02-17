# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


import random
# импорт расскоментируй в своём проекте, но здесь оставь закомментированным
# Генератор случайного математического примера
def generate_math_question(a,b):
    random_operators = ["+", "-", "*", "/"]
    random_number_one = random.randint(a, b)
    random_operator = random.choice(random_operators)
    random_number_two = random.randint(a, b)

    return f"{random_number_one} {random_operator} {random_number_two}"

# print(generate_math_question(0,10))


# Проверка ответа пользователя на правильность
def check_answer(question,answer):
    try:
        return eval(question) == float(answer)
    except ValueError:
        return False



# предыдущие функции добавлены скрыто для тестов

def math_quiz(number_of_questions = 5):
    print("Добро пожаловать в математический тест!")
    correct_answers = 0

    for i in range(number_of_questions):
        question = generate_math_question(1, 10)
        user_answer = input(f"{question} = ")
        if check_answer(question,user_answer):
            correct_answers += 1

    print("Тест завершен.")
    print(f"Вы правильно решили {correct_answers} из {number_of_questions} вопросов.")

    if correct_answers >= number_of_questions * 0.8:
        print("Отлично! Вы получаете оценку A.")
    elif correct_answers >= number_of_questions * 0.6:
        print("Хорошо! Вы получаете оценку B.")
    else:
        print("Попробуйте еще раз. Вы получаете оценку C.")


# Запуск теста
math_quiz(7)

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
