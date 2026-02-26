from character import Character
from random import randint as r
from weapons import Weapon
class Mage(Character):
    def __init__(self, nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico):
        super().__init__(nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico)
        self._burn = 0

    def to_attack(self):
        damage = self._attack * self.critical_calculator() 
        if self._burn == 0:
            self.queimadura()
        if self._burn > 0:
            self._burn -=1
            print("Queimadura aplicada pelo Mage!")
            return damage + 5
        return damage

    def queimadura(self):
        if r(1, 100) <= 35:
            self._burn = 5
    
    def take_damage(self, damage):
        if self.cegueiura():
            print("O Mage aplicou Cegueira! O ataque foi perdido")
        else:
            super().take_damage(damage) 

    def cegueiura(self):
        if r(1, 100) <= 20:
            return True
        return False
    
class Warrior(Character):
    def __init__(self, nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico):
        super().__init__(nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico)
        self._sangrar = 0
        
    def to_attack(self):
        damage = self._attack * self.critical_calculator()
        if self._sangrar == 0:
            self.sangramento()
        if self._sangrar >=1:
            print("O Warrior aplicou Sangramento!")
            self._sangrar -=1
            return damage + 4
        return damage
    
    def sangramento(self):
        if r(1,100) <= 30:
            self._sangrar = 3
    
    def take_damage(self, damage):
        if self.protecao_aumentada():
            print("O Warrior aplicou Protecao de 80%!")
            defesa_original = self._defense
            self._defense = 80
            super().take_damage(damage)
            self._defense = defesa_original
        else:
            super().take_damage(damage)
        
    def protecao_aumentada(self):
        if r(1, 100) <= 10:
            return True
        return False

