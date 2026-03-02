from models.buffs.efeitos import Effects

class Burn(Effects):
    def __init__(self):
        super().__init__(probabilidade=35, name="Queimadura")

    def aplicar(self, relatorio):
        return super().aplicar(relatorio, stacks=5)

    def acaoEfeito(self, relatorio):
        relatorio.damage += 5
        return relatorio
    
    def mensagem_descritiva(self):
        return f"Queimadura aplicada! {self._duracaoEfeito} rounds para o efeito acabar" if self._duracaoEfeito > 1 else "Queimadura aplicada! O efeito acabou."
    
