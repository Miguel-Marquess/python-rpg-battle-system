class ReportAttack:
    def __init__(self, dano):
        self.damage = dano
        self.multiplicador = 1
        self.effects = []

    def relatorio(self):
        return {
            "dano" : self.damage,
            "multiplicador" : self.multiplicador,
            "efeitos" : self.effects
       }

from abc import ABC, abstractmethod
from random import randint as r

class Effects(ABC):
    def __init__(self, probabilidade, stacks):
        self._duracaoEfeito = 0
        self._probabilidade = probabilidade
        self._stacks = 0
    def aplicar(self, relatorio):
        if r(1, 100) <= self._probabilidade:
            self._duracaoEfeito = self._stacks
            relatorio.damage += 5
            return relatorio
        return relatorio
        
    

relatorio = ReportAttack(35)
efeito = Effects(100, 5)
relatorio = efeito.aplicar(relatorio)
print(vars(relatorio))