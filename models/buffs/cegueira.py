from models.buffs.efeitos import Effects

class Cegueira(Effects):
    def __init__(self):
        super().__init__(probabilidade=20, effectDamage=0, name="Cegueira")

    def aplicar(self, relatorio):
        return super().aplicar(relatorio, stacks=1)

    def mensagem_descritiva(self):
        return "Cegueira aplicada! O Ataque do oponente foi perdido."