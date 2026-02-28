from abc import ABC, abstractmethod
from random import randint as r

class Effects(ABC):
    def __init__(self):
        self._duracaoEfeito = 0

    def efeito(self, probabilidade):
        if r(1, 100) <= probabilidade:
            return True
        return False
    
    def Aplicar(self, probabilidade, efeitoQuantidade=0):
        if self.efeito(probabilidade):
            self._duracaoEfeito = efeitoQuantidade
            return True
        return False
    
    @property
    def duracaoEfeito(self):
        return self._duracaoEfeito
    
    def subtrair(self):
        self._duracaoEfeito-=1

    @abstractmethod
    def __str__(self):
        pass
    
