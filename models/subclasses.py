from models.character import Character
from models.buffs.efeitos import Effects
from models.buffs.burn import Burn
from models.buffs.cegueira import Cegueira
from models.relatorio.attack import ReportAttack
from models.relatorio.defense import ReportDefense
from random import randint as r

class Mage(Character):
    def __init__(self, nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico):
        super().__init__(nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico)
        self._burn = Burn()
    def to_attack(self):
        relatorioAtaque = ReportAttack(self._attack) # Sempre ta criando um novo objeto de relatorio, por isso os efeitos d evarios turnos nao tao sendo mostrados
        valorCritico = self.critical_calculator()
        relatorioAtaque.damage = self._attack * valorCritico
        if valorCritico > 1:
            relatorioAtaque.multiplicador = valorCritico
        if self._burn.duracaoEfeito == 0:
            self._burn.Aplicar(35, 5) #35
            if self._burn.__str__() in relatorioAtaque.effects:
                relatorioAtaque.effects.remove(self._burn.__str__())

        if self._burn.duracaoEfeito >= 1:
            relatorioAtaque.effects.append(self._burn.__str__())
            self._burn.subtrair()
            relatorioAtaque.damage += 5
        
        return relatorioAtaque
    
    def take_damage(self, damage):
        cegueira = Cegueira()
        relatorioDefesa = ReportDefense()
        if cegueira.Aplicar(20): #20
            relatorioDefesa._effects.append(cegueira.__str__())
        else:
            super().take_damage(damage)
        relatorioDefesa._life = self._life
        return relatorioDefesa

class Warrior(Character):
    def __init__(self, nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico):
        super().__init__(nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico)
        self._sangrar = 0
        
    def to_attack(self):
        damage = self._attack * self.critical_calculator()
        if self._sangrar == 0:
            if Effects.efeito(30): #30 #3
                self._sangrar=3
                print(f"O Warrior aplicou Sangramento por {self._sangrar} turnos!")
        if self._sangrar >=1:
            self._sangrar -=1
            print(f"Sangramento aplicado! Restam {self._sangrar} turnos para acabar." if self._sangrar > 1 else "Sangramento aplicado! O efeito do Sangramento acabou.")
            return damage + 4
        return damage
    
    def take_damage(self, damage):
        if Effects.efeito: #20
            print("O Warrior aplicou Protecao de 80%!")
            defesa_original = self._defense
            self._defense = 80
            super().take_damage(damage)
            self._defense = defesa_original
        else:
            super().take_damage(damage)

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