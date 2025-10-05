import random
def generate(chiffres):
    minv = 10 ** (chiffres - 1)
    maxv = (10 ** chiffres) - 1
    return random.randint(minv,maxv)
full_name = str(input("Entrez votre nom complet: "))
names = full_name.split()
if len(names) == 1:
    first_name = names[0]
    middle_name = ""
    last_name = "" 
elif len(names) == 2:
    first_name, last_name = names
    middle_name = ""
else:
    first_name, middle_name, last_name = names[:3]
part1 = first_name[:3]
part2 = middle_name[:1] if middle_name else ""
part3 = last_name[-3:] if last_name else ""
choix = str(input("Voulez vous des nombres: "))
if choix == "o":
    chiffres = int(input("Combien de chiffres voulez-vous? "))    
    num = generate(chiffres)
    Username = part1 + part2 + part3 + str(num)
elif choix == "n":
    Username = f"{first_name.lower()}_{last_name.lower()}" if not middle_name else f"{first_name.lower()}_{middle_name.lower()}_{last_name.lower()}"
elif choix == "s":
    chiffres = int(input("Combien de chiffres voulez-vous? "))
    num = generate(chiffres)
    Username = part1 + part2 + part3 + '_' + str(num)
else:
    chiffres = int(input("Combien de chiffres voulez-vous? "))
    num = generate_num(chiffres)
    Username = part1 + '_' + part2 + '_' + part3 + '_' + str(num)
while True:
    print("Votre username est:", Username.lower())
    again = input("Voulez-vous générer un autre? (y/n): ").lower()
    if again == 'y':
        activite = int(input("Entrez une option (1,2,3,4): "))
        if activite == 1:
            Username = part1 + part2 + part3 + str(num)
        elif activite == 2:
            Username = f"{first_name.lower()}_{last_name.lower()}" if not middle_name else f"{first_name.lower()}_{middle_name.lower()}_{last_name.lower()}"
        elif activite == 3:
            Username = part1 + part2 + part3 + "_" + str(num)
        elif activite == 4:
            Username = part1 + '_' + part2 + '_' + part3 + '_' + str(num)
        else:
            print("Option invalide.")
    else:
        print("Fin du programme 👋")
        break