from subclasses import Mage, Warrior
from weapons import Weapon
from random import randint as r
# self, nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico

cajado_arcano = Weapon(ataque=8)
mage = Mage("Rudeus", 90, 9, 14, cajado_arcano, [1.6, 2.0, 2.4], 20)
espada_pesada = Weapon(ataque=7)
warrior = Warrior("Paul", 135, 18, 10, espada_pesada, [1.4, 1.7], 12) 

magew=0
warriorw=0

def battle():  
    while True:
        mage.take_damage(warrior.to_attack())
        if not mage.isalive():
            return "warrior"
        warrior.take_damage(mage.to_attack())
        if not warrior.isalive():
            return "mage"
        
for i in range(0, 200):
    mage._life  = 90
    warrior._life = 135
    winner = battle()
    if winner == "mage":
        magew+=1
    else:
        warriorw+=1
print("-"*40)
print("Mage:",magew,"| Warrior:",warriorw)

print("A diferenca entre as vitorias foi: ", int(magew-warriorw if magew >= warriorw else warriorw-magew))