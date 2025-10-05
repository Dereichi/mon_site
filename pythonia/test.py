import random

def code_game():
    difficulty = int(input("""Choose a difficulty
    level (1. Beginner, 2. Intermediate, 3. Advanced,
    4. Professional, 5. Master, 6. Grand Master,
    7. Champion, 8. Champion II 9. Grand Champion  
    ): """))
    
    attempts = 0
    if difficulty == 1:
        secret_code = [random.randint(1, 3) for _ in range(3)]
        max_attempts = input("Choose number of attempts: ")
        if max_attempts.isdigit():
            max_attempts = int(max_attempts)
        else:
            print("Invalid input. Setting attempts to 5.")
            max_attempts = 15
    elif difficulty == 2:
        min_num = int(input("Enter the minimum number for the range: "))
        max_num = int(input("Enter the maximum number for the range: "))
        secret_code = [random.randint(min_num, max_num) for _ in range(4)]
        max_attempts = 15
    elif difficulty == 3:
        secret_code = [random.randint(1, 7) for _ in range(5)]
        max_attempts = 12
    elif difficulty == 4:
        secret_code = [random.randint(1, 9) for _ in range(6)]
        max_attempts = 12
    elif difficulty == 5:
        secret_code = [random.randint(1, 11) for _ in range(7)]
        max_attempts = 10   
    elif difficulty == 6:
        secret_code = [random.randint(1, 13) for _ in range(8)]
        max_attempts = 10
    elif difficulty == 7:
        secret_code = [random.randint(10, 30) for _ in range(9)]
        max_attempts = 9
    elif difficulty == 8:
        secret_code = [random.randint(0, 100) for _ in range(10)]
        max_attempts = 7
    elif difficulty == 9:
        min_num = int(input("Enter the minimum number for the range: "))
        max_num = 10000
        secret_code = [random.randint(min_num, max_num) for _ in range(11)]
        max_attempts = 5
    if difficulty < 1 or difficulty > 9:
        print("Invalid difficulty level. Please choose a number between 1 and 9.")
        return
    
    while attempts < max_attempts:
        guess = input(f"Attempt {attempts + 1}/{max_attempts}. Enter your guess (space-separated numbers): ")
        guess_numbers = guess.split()
        
        if len(guess_numbers) != len(secret_code) or not all(num.isdigit() for num in guess_numbers):
            print(f"Please enter exactly {len(secret_code)} numbers.")
            continue
        
        guess_numbers = [int(num) for num in guess_numbers]
        attempts += 1
        
        if guess_numbers == secret_code:
            print("Congratulations! You've guessed the secret code!")
            return
        
        correct_position = sum(1 for i in range(len(secret_code)) if guess_numbers[i] == secret_code[i])
        correct_number = sum(min(guess_numbers.count(n), secret_code.count(n)) for n in set(guess_numbers)) - correct_position
        
        print(f"Correct numbers in correct position: {correct_position}")
        print(f"Correct numbers but in wrong position: {correct_number}")