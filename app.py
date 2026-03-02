from models.battle.batalha import Batalha

def battle():
    batalha = Batalha()
    print("-"*40)
    print(batalha.fullBattle())

if __name__ == "__main__":
    battle()