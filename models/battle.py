from models.subclasses import Mage, Warrior, Archer
from models.weapons import Weapon

# self, nome, vida, defesa, ataque, weapon, taxa_critico, chance_critico

cajado_arcano = Weapon(ataque=8)
mage = Mage("Mago", 90, 9, 14, cajado_arcano, [1.6, 2.0, 2.4], 20)
espada_pesada = Weapon(ataque=7)
warrior = Warrior("Guerreiro", 135, 18, 10, espada_pesada, [1.4, 1.7], 12) 
arco_longo = Weapon(ataque=9)
archer = Archer("Arqueiro", 95, 11, 13, arco_longo, [1.8, 2.3, 3.0], 32)



def fight_round(heroi, oponente):  
    heroi.take_damage(oponente.to_attack())
    if not heroi.isalive():
        return "oponente"
    oponente.take_damage(heroi.to_attack())
    if not oponente.isalive():
        return "heroi"
    
def battle():
    while True:
        try:
            herois = [mage, warrior, archer]
            print("BATALHA RPG".center(40, "-"))
            for p, h in enumerate(herois, start=1):
                print(p,"-",h)
            print("-"*40)
            while True:
                heroi = input("Escolha seu heroi: ")
                oponente = input("Escolha seu oponente: ")
                if heroi in "123" and oponente in "123":
                    break
            print(" A BATALHA COMECOU ".center(40, "-"))   
            batalhas = 1
            while True:
                print(f" Informacoes do {batalhas}º round! ".center(40,"-"))
                r = fight_round(herois[int(heroi)-1], herois[int(oponente)-1])
                print(herois[int(heroi)-1],"|",herois[int(oponente)-1])
                print("-"*40)
                batalhas+=1
                if r == "heroi":
                    return print("O seu heroi ganhou! Parabens.")
                elif r == "oponente":
                    return print("O seu oponente ganhou! Tente novamente.")
                else:
                    p = input("Pressione qualquer tecla pra continuar!\n>>> ")
        except (ValueError, IndexError):
            print("Escolha uma opcao valida!".center(40, "="))
        except Exception as e:
            print(e)