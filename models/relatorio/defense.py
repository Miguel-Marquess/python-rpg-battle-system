class ReportDefense:
    def __init__(self):
        self._effects =[]
        self._life = 0
        self.damage = 0 
        self.defense = 0
    def relatorio(self):
        valores = {
            "dano" : self.damage,
            "efeitos" : self._effects,
            "vida" : self._life,
            "defesa" : self.defense
        }
        
        return valores