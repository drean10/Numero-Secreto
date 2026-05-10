import random

def play_guessing_game():
    valor_minimo = 1
    valor_maximo = 100
    secret_number = random.randint(valor_minimo, valor_maximo)

    print(f"Estou pensando em um número entre {valor_minimo} e {valor_maximo}.")

    guess_count = 0

    while True:
        try:
            guess = int(input("Dê um palpite: "))
            guess_count += 1
        except ValueError:
            print("Input inválido. Por favor, digite um número inteiro.")
            continue

        if guess < secret_number:
            print("Muito baixo!")
        elif guess > secret_number:
            print("Muito Alto!")
        else:
            print(f"Parabéns! Você adivinhou o número em {guess_count} suposições!")
            break

# Start the game
play_guessing_game()