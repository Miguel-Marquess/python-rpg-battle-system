from models.character import Character
from random import randint as r

class Mage(Character):
    def __init__(self, nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico):
        super().__init__(nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico)
        self._burn = 0

    def to_attack(self):
        damage = self._attack * self.critical_calculator() 
        if self._burn == 0:
            if self.queimadura():
                print(f"Queimadura aplicada pelo Mage por {self._burn} turnos!")
        if self._burn >= 1:
            self._burn -=1
            print(f"Queimadura aplicada! Restam {self._burn} para acabar." if self._burn > 1 else "Queimadura aplicada! O efeito de Queimadura acabou.")
            return damage + 5
        return damage

    def queimadura(self):
        if r(1, 100) <= 35:
            self._burn = 5
            return True
        return False
    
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
            if self.sangramento():
                print(f"O Warrior aplicou Sangramento por {self._sangrar} turnos!")
        if self._sangrar >=1:
            self._sangrar -=1
            print(f"Sangramento aplicado! Restam {self._sangrar} turnos para acabar." if self._sangrar > 1 else "Sangramento aplicado! O efeito do Sangramento acabou.")
            return damage + 4
        return damage
    
    def sangramento(self):
        if r(1,100) <= 30:
            self._sangrar = 3
            return True
        return False
    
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
        if r(1, 100) <= 20:
            return True
        return False

class Archer(Character):
    def __init__(self, nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico):
        super().__init__(nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico)
        self._veneno = 0

    def to_attack(self):
        damage = self._attack * self.critical_calculator()
        if self._veneno == 0:
            if self.envenenamento():
                print("O Archer aplicou veneno por 4 turnos!")
        if self._veneno >= 1:
            self._veneno -=1
            print(f"Veneno aplicado! Restam {self._veneno} turnos para acabar." if self._veneno > 1 else "Veneno aplicado! O efeito do Veneno acabou.")
            return damage + 3
        return damage
    
    def take_damage(self, damage):
        if self.desviar():
            print("O archer desviou do ataque! Nenhum dano sofrido.")
        else:
            super().take_damage(damage)

    def envenenamento(self):
        if r(1, 100) <= 30:
            self._veneno = 4
            return True
        return False

    def desviar(self):
        if r(1, 100) <= 20:
            return True
        return False