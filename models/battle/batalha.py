from models.subclasses import Mage, Warrior, Archer
from models.battle.attackround import attackround
from models.battle.defenseround import defenseround
from models.weapons import Weapon
from random import choice

def herois():
    cajado_arcano = Weapon(name="Cajado Arcano", ataque=8)
    mage = Mage("Mago", 90, 9, 14, cajado_arcano, [1.6, 2.0, 2.4], 20)
    espada_pesada = Weapon(name="Espada Pesada", ataque=7)
    warrior = Warrior("Guerreiro", 135, 18, 10, espada_pesada, [1.4, 1.7], 12) 
    arco_longo = Weapon(name="Arco Longo",ataque=9)
    archer = Archer("Arqueiro", 95, 11, 13, arco_longo, [1.8, 2.3, 3.0], 32)
    return [mage, warrior, archer]

def escolha_heroi(aleatorio=False):
    while True:
        try:
            listaHerois = herois()
            if not aleatorio:
                print("ESCOLHA SEU CAMPEAO".center(40, "-"))
                for p, heroi in enumerate(listaHerois, start=1):
                    print(f"{p} - {heroi}")
                heroi = int(input("Digite a posicao\n>>> "))
                if heroi <= 0:
                    raise ValueError
                escolhido = listaHerois[heroi-1]
                return escolhido
            else:
                return choice(listaHerois)
        except (IndexError, ValueError):
            print("Digite uma opcao valida.")

class Batalha:
    def __init__(self):
        self.heroi = escolha_heroi()
        self.oponente = escolha_heroi(aleatorio=True)
        self._relatorioAtaque = {}
        self._relatorioDefesa = {}

    def figth_round(self, turno=0):
        if not turno:
            self._relatorioAtaque = self.heroi.to_attack()    
            self._relatorioDefesa = self.oponente.take_damage(self._relatorioAtaque.damage)
        else:
            self._relatorioAtaque = self.oponente.to_attack()
            self._relatorioDefesa = self.heroi.take_damage(self._relatorioAtaque.damage)
    def InformacoesAtaque(self):
        return self._relatorioAtaque.relatorio()
    
    def InformacoesDefesa(self):
        return self._relatorioDefesa.relatorio()
    
    def fullBattle(self):
        while True:
            self.figth_round()
            attackround(atacante=self.heroi.nick, infoattack=self.InformacoesAtaque())
            defesaoponente = defenseround(defensor=self.oponente.nick, infodefender=self.InformacoesDefesa())
            if defesaoponente == self.oponente.nick:
                print("-"*40)
                return "O Oponente perdeu! Parabens."
            self.figth_round(1)
            attackround(atacante=self.oponente.nick, infoattack=self.InformacoesAtaque())
            defesaheroi = defenseround(defensor=self.heroi.nick, infodefender=self.InformacoesDefesa())
            if defesaheroi == self.heroi.nick:
                print("-"*40)    
                return "O seu heroi perdeu! Tente novamente."
            