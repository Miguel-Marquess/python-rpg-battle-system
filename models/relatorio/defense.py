class ReportDefense:
    def __init__(self):
        self._effects =[]
        self._life = 0

    def relatorio(self):
        return {
            "efeitos" : self._effects,
            "vida" : self._life
        }