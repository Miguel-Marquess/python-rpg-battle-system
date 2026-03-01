class ReportDefense:
    def __init__(self):
        self._effects =[]
        self._life = 0
        self.defense= 0
        
    def relatorio(self):
        valores = {
            "efeitos" : self._effects,
            "vida" : self._life
        }
        if self.defense:
            valores["resistencia"] = self.defense
        
        return valores