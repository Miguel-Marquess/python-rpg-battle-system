from models.buffs.efeitos import Effects

class Veneno(Effects):
    def __init__(self):
        super().__init__(probabilidade=30, name="Envenenamento")

    def aplicar(self, relatorio):
        return super().aplicar(relatorio, stacks=4)
    
    def acaoEfeito(self, relatorio):
        relatorio.damage += 3
        return relatorio
    
    def mensagem_descritiva(self):
        return f"Veneno aplicado! {self._duracaoEfeito} turnos para acabar" if self._duracaoEfeito > 1 else "Veneno aplicado! O efeito acabou."