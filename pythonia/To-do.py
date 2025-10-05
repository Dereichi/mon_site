import random
from datetime import datetime

def username():
    name = str(input("Enter your name: "))
    adjective = ["awesome", "dangerous", "beautiful", "fearless", "genius"]
    noun = ["animal", "tiger", "lion", "wolf", "goat"]
    chiffre = int(input("Enter your digits: "))
    min_chiffre = 10 ** (chiffre - 1)
    max_chiffre = (10 ** chiffre) - 1
    return f"{random.choice(adjective)}_{random.choice(noun)}_{name.strip().lower()}_{random.randint(min_chiffre, max_chiffre)}"

def add_task(tasks, descript):
    task = {"task": descript, "created": datetime.now().strftime("%d/%m/%Y, %H:%M:%S"), "done": False}
    if any(t["task"] == descript for t in tasks):
        proceed = str(input("y/n?"))
        if proceed == 'y':
            tasks.append(task)
        elif proceed == 'n':
            print("Task will not be added")
    else:
        tasks.append(task)
    return task

def complete_task(tasks, task_number):
    if 1 <= task_number <= len(tasks):
        tasks[task_number - 1]["done"]
        print("Task completed ✅")
        return True
    return False

def remove_task(tasks, task_number):
    if 1 <= task_number <= len(tasks):
        tasks.pop(task_number - 1)
        print("Task removed 🗑️")
        return True
    return False

usernametype = int(input("Username generation, 1. Auto 2. Custom: "))
if usernametype == 1:
    print(username().lower())
elif usernametype == 2:
    full_name = str(input("Enter your full name: "))
    names = full_name.split()
    if len(names) == 1:
        first_name = names[0]
        middle_name = ""
        last_name = ""
    elif len(names) == 2:
        first_name, last_name = names[0], names[1]
        middle_name = ""
    else:
        first_name, middle_name, last_name = names[:3]
    un = first_name[:3] if middle_name else "" if last_name else ""
    deux = middle_name[:3] if middle_name else "" if last_name else ""
    trois = last_name[-3:] if middle_name else "" if last_name else ""

    digits = random.randint(100, 999)

    username = un + deux + trois + str(digits)
    print(f"your username is {username.lower()}")
else:
    print("Invalid option")
    print(username().lower())

password = str(input("Enter password: "))
print("Confirmed 👍")

tasks = []

confirm = str(input("Confirm password"))
if confirm == password:
    while True:
        print("\n📑 Welcome to to-do list ")
        status = "✅"
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task['task']} (added {task['created']}) {status}")
        print("\nOptions: 1. Add task, 2. Complete task, 3. Remove task, 4. Quit ")
        choice = int(input())
        if choice == 1:
            description = str(input("Enter the tasks description: "))
            add_task(tasks, description)
            print("Task successfully added ✨")
        elif choice == 2:
            num = int(input("Task number to complete: "))
            complete_task(tasks, num)
            print("Task completed 👍")
        elif choice == 3:
            num = int(input("Task number to complete: "))
            remove_task(tasks, num)
            print("Task removed 🗑️")
        elif choice == 4:
            verdict = str(input("Do you want to quit? yes/no "))
            if verdict == "yes":
                print("Quitting program....")
                break
            elif verdict == "no":
                print("continuing program")
        else:
            print("Invalid choice 👎")
else:
    print("Wrong password, cannot access to-do list ❌")