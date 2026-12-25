def guess_game(secret_number, guess):
    if guess == secret_number:
        return "Угадал!"
    elif guess < secret_number:
        return "Больше"
    else:
        return "Меньше"

# TEST
# print(guess_game(50, 30))
# print(guess_game(50, 70))
# print(guess_game(50, 50))