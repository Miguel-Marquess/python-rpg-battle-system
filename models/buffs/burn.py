from models.buffs.efeitos import Effects

class Burn(Effects):
    def __str__(self):
        return f"Queimadura aplicada! {self._duracaoEfeito} rounds para o efeito acabar" if self._duracaoEfeito > 1 else "Queimadura aplicada! O efeito acabou."
    
