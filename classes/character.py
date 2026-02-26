
    # polimorfismo( Pode sobrescrever os metodos de uma classe pai)
    # herenca(uma classe hrda os atributos e metodos de uma classe pai, pode sobrescrever os metodos existentes e criar seus propiosn atributos e metodsop)
    # composicao(Um objeto receber outro ou varios objetos)

from random import randint
from random import choice
from abc import ABC, abstractmethod
class Character(ABC):
    damage = 0
    def __init__(self, nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico):
        self.nick = nome
        self._life = vida + weapon.life
        self._defense = defesa + weapon.defense
        self._attack = ataque + weapon.attack
        self.waepon = weapon
        self.multiplicador = taxa_critico 
        self.chance_critico =  chance_critico + weapon.critical
    
    def critical_calculator(self):
        critical_roll = randint(1, 100)
        if critical_roll <= self.chance_critico:
            return choice(self.multiplicador)
        return 1
        
    @abstractmethod
    def to_attack(self):
        pass

    @abstractmethod # take damage da classe pai
    def take_damage(self, damage):
        damage *= (100 / (100 + self._defense))
        if self._life >= damage:
            self._life -= damage
        else:
            self._life -= self._life

    def isalive(self):
        if self._life > 0:
            return True
        else:
            return False

    def __str__(self):
        return f"Nick: {self.nick} | Vida restante: {self._life}"
    
