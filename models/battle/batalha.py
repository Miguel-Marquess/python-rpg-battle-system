from models.subclasses import Mage, Warrior, Archer
from models.weapons import Weapon

class Batalha:
    def __init__(self, heroi1, heroi2):
        self.heroi1 = heroi1
        self.heroi2 = heroi2
        self._relatorioAtaque = {}
        self._relatorioDefesa = {}
    def figth_round(self):
        self._relatorioAtaque = self.heroi2.to_attack()    
        self._relatorioDefesa = self.heroi1.take_damage(self._relatorioAtaque.damage)
        
    def InformacoesAtaque(self):
        return self._relatorioAtaque.relatorio()
    
    def InformacoesDefesa(self):
        return self._relatorioDefesa.relatorio()
    
