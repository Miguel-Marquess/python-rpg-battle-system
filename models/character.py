from random import randint
from random import choice
from models.relatorio.attack import ReportAttack
from models.relatorio.defense import ReportDefense
from abc import ABC, abstractmethod

class Character(ABC):
    damage = 0
    def __init__(self, nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico, attack_effect, defense_effect):
        self.nick = nome
        self._life = vida + weapon.life
        self._defense = defesa + weapon.defense
        self._attack = ataque + weapon.attack
        self.weapon = weapon
        self.multiplicador = taxa_critico 
        self.chance_critico =  chance_critico + weapon.critical
        self._attack_effect = attack_effect
        self._defense_effect = defense_effect
    
    def critical_calculator(self):
        critical_roll = randint(1, 100)
        if critical_roll <= self.chance_critico:
            return choice(self.multiplicador)
        return 1
    
    def to_attack(self):
        relatorioAttack = ReportAttack(self._attack)
        valorCritico = self.critical_calculator()
        relatorioAttack.damage *= valorCritico
        if valorCritico > 1:
            relatorioAttack.multiplicador = valorCritico
        return self._attack_effect.aplicar(relatorioAttack)

# take damage da classe pai
    def take_damage(self, damage):
        relatorioDefesa = ReportDefense()
        relatorioDefesa.damage = damage
        relatorioDefesa.defense = self._defense
        relatorioDefesa = self._defense_effect.aplicar(relatorioDefesa)
        relatorioDefesa.damage *= 100 / (100 + relatorioDefesa.defense)
        if self._life >= relatorioDefesa.damage:
            self._life -= relatorioDefesa.damage
        else:
            self._life -= self._life
        relatorioDefesa._life = self._life
        return relatorioDefesa

    def __str__(self):
        return f"{self.nick} | Vida: {int(self._life)} | Dano: {self._attack} | Arma: {self.weapon}"
    
