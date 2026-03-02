from abc import ABC, abstractmethod
from random import randint as r

class Effects(ABC):
    @abstractmethod
    def __init__(self, probabilidade, name):
        self._nameEffect = name
        self._duracaoEfeito = 0
        self._probabilidade = probabilidade

    @abstractmethod
    def aplicar(self, relatorio, stacks):
        if self._duracaoEfeito == 0:
            if r(1, 100) <= self._probabilidade:
                self._duracaoEfeito = stacks
        if self._duracaoEfeito >= 1:
            relatorio = self.acaoEfeito(relatorio)
            relatorio._effects.append(self.mensagem_descritiva())
            self._duracaoEfeito-=1
            return relatorio
        return relatorio

    @abstractmethod
    def acaoEfeito(self, relatorio):
        pass

    @abstractmethod
    def mensagem_descritiva(self):
        pass
