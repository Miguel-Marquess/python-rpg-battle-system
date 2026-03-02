from models.character import Character
from models.buffs.burn import Burn
from models.buffs.cegueira import Cegueira
from models.buffs.sangrar import Sangrar
from models.buffs.protecaoaumentada import Protecao80
from models.buffs.veneno import Veneno
from models.buffs.desviar import Desviar


class Mage(Character):
    def __init__(self, nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico):
        super().__init__(nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico, attack_effect=Burn(),defense_effect=Cegueira())

class Warrior(Character):
    def __init__(self, nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico):
        super().__init__(nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico, attack_effect=Sangrar(), defense_effect=Protecao80())

class Archer(Character):
    def __init__(self, nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico):
        super().__init__(nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico, attack_effect=Veneno(), defense_effect=Desviar())

    