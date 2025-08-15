#Characters
wizard = "Wizard"
elf = "Elf"
human = "Human"

#Points
wizard_hp = 70
elf_hp = 60
human_hp = 50

#Damage
wizard_damage = 150
elf_damage = 100
human_damage = 20

#Dragon
dragon_hp = 300
dragon_damage = 50

print ("1 Wizard")
print ("2 Elf")
print ("3 Human")

choice = input("Choose your character (1-3): ")


while True:
    print  ("1 Wizard")
    print  ("2 Elf")
    print  ("3 Human")
    choice = input("Choose your character (1-3): ")
    if choice == "1":
        character = wizard
        my_hp = wizard_hp
        my_damage = wizard_damage
        break
    elif choice == "2":
        character = elf
        my_hp = elf_hp
        my_damage = elf_damage
        break
    elif choice == "3":
        character = human
        my_hp = human_hp
        my_damage = human_damage
        break
    else:
        print("Unknown character")


        while True:
            dragon_hp = dragon_hp - my_damage
            print("The", character, "damaged the Dragon!")
            print("The Dragon has", dragon_hp, "HP left")
            if dragon_hp <= 0:
                print("The Dragon has lost the battle")
                break
            my_hp = my_hp - dragon_damage
            print("The Dragon strikes back at", character)
            print("The", character, "has", my_hp, "HP left")
            if my_hp <= 0:
                print("The", character, "has lost the battle")
                break






