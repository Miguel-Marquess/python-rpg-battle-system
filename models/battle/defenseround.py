def defenseround(defensor, infodefender):
    if infodefender["vida"] > 1:
        print(f" DEFESA DO {defensor} ".center(40, "-"))
        if infodefender["efeitos"]:
            print(f"{defensor} aplicou efeitos para se defender!")
            for e in infodefender["efeitos"]:
                print(e)
        print(f"Vida do {defensor}:",int(infodefender["vida"]))
    else:
        return defensor
        