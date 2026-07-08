from random import randint

number = randint(1, 100)
print('Угадайте число от 1 до 100!')

while True:
    guess = int(input('Введите ваше число: '))

    if guess < number:
        print('Ваше число меньше того, что загадано. Попробуйте еще раз.')
    if guess > number:
        print('Ваше число больше того, что загадано. Попробуйте еще раз.')
    if guess == number:
        print('Поздравляем! Вы угадали число!')
        break    
print('Отличная интуиция! Вы угадали число :)')