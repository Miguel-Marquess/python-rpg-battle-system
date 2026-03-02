from models.buffs.efeitos import Effects

class Desviar(Effects):
    def __init__(self):
        super().__init__(probabilidade=20, name="Desviar")

    def aplicar(self, relatorio):
        return super().aplicar(relatorio, stacks=1)
    
    def acaoEfeito(self, relatorio):
        relatorio.damage = 0
        return relatorio
    
    def mensagem_descritiva(self):
        return "Desviar aplicado! O ataque do oponente foi perdido."