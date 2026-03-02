def attackround(atacante, infoattack):
    print(f" ATAQUE DO {atacante} ".center(40, "-"))
    print(f"Dano causado pelo {atacante}:",int(infoattack["dano"]))
    if infoattack["multiplicador"] > 1:
        print(f"CRITICOOO!!!! O Ataque do {atacante} foi aumentado em {infoattack["multiplicador"]}")
    if infoattack["efeitos"]:
        print(f"{atacante} usou efeitos pra aumentar o ataque! ")
        for e in infoattack["efeitos"]:
            print(e)
