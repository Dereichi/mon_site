import random
from datetime import datetime

def username():
	full_names = str(input("Enter your full name: ")).lower().strip().split()
	adjective = ["fast", "genius", "brave", "lone", "powerful"]
	nouns = ["lion", "tiger", "eagle", "shark", "wolf"]
	chiffre = int(input("Enter your digits: "))
	min_chiffre = 10 ** (chiffre - 1)
	max_chiffre = (10 ** chiffre) - 1
	digits = random.randint(min_chiffre, max_chiffre)
	username = f"{random.choice(adjective)}_{random.choice(nouns)}_{''.join(full_names)}_{digits}"
	return username

def add_task(tasks, descript):
	task = {"task": descript, "created": datetime.now().strftime("%d/%m/%Y, %H:%M:%S"), "done": False	}
	if any(t["task"] == descript for t in tasks):
		proceed = str(input("y/n? "))
		if proceed == 'y':
			tasks.append(task)
		elif proceed == 'n':
			print("Task will not be added")	
	else:
		tasks.append(task)
	return task

def complete_task(tasks, task_number):
    if 1 <= task_number <= len(tasks):
        if tasks[task_number - 1]["done"]:
            print("Task is already completed!")
            return False
        tasks[task_number - 1]["done"] = True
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
	full_name = str(input("Enter your full name: ")).lower().strip()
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
	
	un = first_name[:3] if middle_name else first_name[:6] if last_name == "" else first_name[:3]
	deux = middle_name[:3] if middle_name else "" if last_name == "" else last_name[-3:]
	trois = last_name[-3:] if middle_name else "" if last_name == "" else last_name[-3:]

	digits = random.randint(100, 999)

	username = un + deux + trois + str(digits)
	print(f"Your username is {username.lower()}")
else:
	print("Invalid option")
	print(username().upper())

password = str(input("Enter password: "))
print("Confirmed 👍")

tasks = []
confirm = str(input("Confirm password: "))
while confirm != password:
	confirm = str(input("Incorrect password, try again: "))
	if confirm == password:
		print("Access granted ✅")
		break

while True:
	print("\n📑 Welcome to to-do list app, have a great time 😎")
	for idx, task in enumerate(tasks, 1):
		done_status = "✅" if task["done"] else "❌"
		print(f"{idx}. {task['task']} (Created: {task['created']}) - Status: {done_status}")
	print("\nOptions:\n1. Add Task\n2. Complete Task\n3. Remove Task\n4. Exit")
	choice = input("Choose an option (1-4): ")
	if choice == '1':
		descript = str(input("Enter task description: "))
		add_task(tasks, descript)
	elif choice == '2':
		task_number = int(input("Enter task number to complete: "))
		if not complete_task(tasks, task_number):
			print("Invalid task number")
		else:
			complete_task(tasks, task_number)	
			print("Task completed")
	elif choice == '3':
		task_number = int(input("Enter task number to remove: "))
		if not remove_task(tasks, task_number):
			print("Invalid task number")
		else:
			remove_task(tasks, task_number)	
			print("Task removed")
	elif choice == '4':
		decision = str(input("Are you sure you want to exit? (y/n): "))
		if decision.lower() == 'y':
			print("Exiting the to-do list app. Goodbye! 👋")
			Exit = str(input("Press Enter to exit app..."))
			if Exit == "":
				break
			else:
				print("Welcome back to the app!")
				verdict = input("Do you want to continue? (y/n): ")
				if verdict == 'y':
					continue
				elif verdict == 'n':
					print("Exiting the to-do list app. Goodbye! 👋")
					break
		else:
			continue