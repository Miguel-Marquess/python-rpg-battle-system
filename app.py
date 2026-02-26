from classes.character import *
from classes.weapons import *



# nome, life, defense, attack, weapon, critical[]
#attack, defense, critical, life=0
romario = 0
pele = 0
while romario < 10 and pele < 10:
    weapon_main1 = Weapon(ataque=7, vida=5, critical=4)
    main1 = Character("Romario", vida=100, defesa=10, ataque=10, weapon=weapon_main1, taxa_critico=[1.2, 1.3], chance_critico=13)
    weapon_main2 = Weapon(defesa=10, ataque=4, vida=7)
    main2 = Character("Pele", vida=120, defesa=30, ataque=9, weapon=weapon_main2, taxa_critico=[1.3, 1.4], chance_critico=11)
    while True:
        # Perosnagem 1 ataque
        # Verifica se o perosonagem 2 morreu ou nao
        main2.take_damage(main1.to_attack(main2.defense))
        #Perosnagem 2 ataque
        # verifica se o perosnagem 1 esta vivo
        main1.take_damage(main2.to_attack(main1.defense))

        if not main2.isalive():
            print(f"O VENCEDOR: {main1}")
            print("-"*40)
            print(f"O PERDEDOR: {main2}")
            print("-"*40)
            romario += 1
            break
        if not main1.isalive():
            print("-"*40)
            print(f"O VENCEDOR: {main2}")
            print("-"*40)
            print(f"O PERDEDOR: {main1}")
            print("-"*40)
            pele += 1
            break
print(f"Romario venceu: {romario}")
print("-"*40)
print(f"Pele venceu: {pele}")