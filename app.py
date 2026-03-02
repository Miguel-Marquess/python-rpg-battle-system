from models.battle.batalha import Batalha
from models.subclasses import Mage, Warrior, Archer
from models.weapons import Weapon

cajado_arcano = Weapon(ataque=8)
mage = Mage("Mago", 90, 9, 14, cajado_arcano, [1.6, 2.0, 2.4], 20)
espada_pesada = Weapon(ataque=7)
warrior = Warrior("Guerreiro", 135, 18, 10, espada_pesada, [1.4, 1.7], 12) 
arco_longo = Weapon(ataque=9)
archer = Archer("Arqueiro", 95, 11, 13, arco_longo, [1.8, 2.3, 3.0], 32)

batalha = Batalha(warrior, archer)

if __name__ == "__main__":
    while True:
        batalha.figth_round() 
        ataqueheroi1 = batalha.InformacoesAtaque()
        defesaheroi2 = batalha.InformacoesDefesa()
        print("Dano causado",ataqueheroi1["dano"])
        if ataqueheroi1["multiplicador"] > 1:
            print(f"CRITICOOO!!!! O Ataque foi aumentado em {ataqueheroi1["multiplicador"]}")

        

