from models.buffs.efeitos import Effects

class Protecao80(Effects):
    def __init__(self):
        super().__init__(probabilidade=20, name="Protecao aumentada 80%")

    def aplicar(self, relatorio):
        return super().aplicar(relatorio, stacks=1)
    
    def acaoEfeito(self, relatorio): #futuramente, os calculos de defesa dos efeitos de protecao poderao virar uma funcao a parte
        relatorio.defense = 80
        return relatorio

    def mensagem_descritiva(self):
        return "Protecao aumentada em 80%!"