class ReportAttack:
    def __init__(self, dano):
        self.damage = dano
        self.multiplicador = 1
        self._effects = []

    def relatorio(self):
        return {
            "dano" : self.damage,
            "multiplicador" : self.multiplicador,
            "efeitos" : self._effects
       }


