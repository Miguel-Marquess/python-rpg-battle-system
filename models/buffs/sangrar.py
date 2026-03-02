from models.buffs.efeitos import Effects

class Sangrar(Effects):
    def __init__(self):
        super().__init__(probabilidade=30, name="Sangramento") # eu consigo colocar parametros obrigatorios na classe pai e definilos na classe filha
    
    def aplicar(self, relatorio):
        return super().aplicar(relatorio, stacks=3)
    
    def acaoEfeito(self, relatorio):
        relatorio.damage += 4
        return relatorio
    
    def mensagem_descritiva(self):
        return f"Sangramento aplicado! {self._duracaoEfeito} turnos para acabar." if self._duracaoEfeito > 1 else "Sangramento aplicado! O efeito acabou."
    