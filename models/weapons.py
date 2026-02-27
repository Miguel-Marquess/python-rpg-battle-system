class Weapon:
    
    def __init__(self, ataque=0, defesa=0, critical=0, vida=0):
        self._attack = ataque
        self._defense = defesa
        self._critical = critical
        self._life = vida

    @property
    def critical(self):
        return self._critical
    
    @property
    def attack(self):
        return self._attack
    
    @property
    def defense(self):
        return self._defense
    
    @property
    def life(self):
        return self._life