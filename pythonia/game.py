import random

def code_game():
    difficulty_level = input(
        "Choose difficulty: \n"
        "1. Beginner\n2. Intermediate\n3. Advanced\n4. Expert\n"
        "5. Master\n6. Legendary\n7. Godlike\n8. Impossible\n9. Ultimate\n"
        "Your choice: "
    ).lower()

    attempts = 0

    if difficulty_level in ['1', 'beginner']:
        max_attempts = int(input("Choose attempts (default 10): ") or 10)
        secret_code = ''.join(random.choices('0123456789', k=3))

    elif difficulty_level in ['2', 'intermediate']:
        max_attempts = int(input("Choose attempts (default 10): ") or 10)
        secret_code = ''.join(random.choices('0123456789', k=4))

    elif difficulty_level in ['3', 'advanced']:
        max_attempts = int(input("Choose attempts (default 9): ") or 9)
        secret_code = ''.join(random.choices('0123456789', k=5))

    elif difficulty_level in ['4', 'expert']:
        max_attempts = int(input("Choose attempts (default 9): ") or 9)
        secret_code = ''.join(random.choices('0123456789', k=6))

    elif difficulty_level in ['5', 'master']:
        max_attempts = 8
        secret_code = ''.join(random.choices('0123456789', k=7))

    elif difficulty_level in ['6', 'legendary']:
        max_attempts = 7
        secret_code = ''.join(random.choices('0123456789', k=8))

    elif difficulty_level in ['7', 'godlike']:
        max_attempts = 6
        secret_code = ''.join(random.choices('0123456789', k=9))

    elif difficulty_level in ['8', 'impossible']:
        max_attempts = 5
        secret_code = ''.join(random.choices('0123456789', k=10))

    elif difficulty_level in ['9', 'ultimate']:
        max_attempts = 4
        secret_code = ''.join(random.choices('0123456789', k=11))

    else:
        print("Invalid difficulty level. Please choose again.")
        return

    print("\nGame started! Try to guess the secret code.\n")

    while attempts < max_attempts:
        guess = input(f"Attempt {attempts + 1}/{max_attempts}. Enter your guess: ")
        attempts += 1

        if guess == secret_code:
            print("🎉 Congratulations! You've guessed the code!")
            break

        correct_positions = sum(1 for a, b in zip(guess, secret_code) if a == b)
        correct_digits = sum(min(guess.count(d), secret_code.count(d)) for d in set(guess))

        print(f"✅ Correct digits in correct positions: {correct_positions}")
        print(f"🔄 Correct digits but in wrong positions: {correct_digits - correct_positions}")
        print(f"⌛ Attempts left: {max_attempts - attempts}\n")

    else:
        print(f"❌ Game over! The secret code was {secret_code}.")

    retry = input("Do you want to play again? (yes/no): ").lower()
    if retry in ['yes', 'y']:
        code_game()
    else:
        print("Thanks for playing!")

code_game()
