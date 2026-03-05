# RPG Battle System (Python)

Sistema simples de batalha em RPG desenvolvido em Python com foco em orientação a objetos e modularização de código.

O projeto simula batalhas entre diferentes classes de personagens, cada uma com habilidades, armas e efeitos únicos.

---

## Resumo

Este projeto implementa um sistema de combate baseado em turnos onde dois personagens lutam até que um deles perca toda a vida.

O sistema inclui:

- classes de personagens
- armas com atributos
- efeitos de status
- sistema de crítico
- cálculos de dano e defesa
- relatórios detalhados de combate

O objetivo do projeto é demonstrar conceitos de programação orientada a objetos aplicados a um sistema de batalha.

---

## Estrutura do Projeto

```
models
│
├── battle
│   ├── batalha.py
│   ├── attackround.py
│   └── defenseround.py
│
├── buffs
│   ├── efeitos.py
│   ├── burn.py
│   ├── sangrar.py
│   ├── veneno.py
│   ├── cegueira.py
│   ├── desviar.py
│   └── protecaoaumentada.py
│
├── relatorio
│   ├── attack.py
│   └── defense.py
│
├── character.py
├── subclasses.py
└── weapons.py

app.py
```

---

# Como o sistema funciona

O sistema de batalha segue o seguinte fluxo:

1. O jogador escolhe um herói.
2. Um oponente é selecionado aleatoriamente.
3. A batalha ocorre em rodadas.
4. Cada rodada possui:

- ataque
- aplicação de efeitos
- cálculo de defesa
- atualização da vida

5. O combate termina quando a vida de um personagem chega a zero.

---

# Classes de Personagem

## Mage

Efeitos:

- Burn
- Cegueira

---

## Warrior

Efeitos:

- Sangrar
- Proteção aumentada 80%

---

## Archer

Efeitos:

- Veneno
- Desviar

---

# Sistema de Efeitos

Os efeitos são implementados através de uma classe base abstrata chamada `Effects`.

Cada efeito possui:

- probabilidade de ativação
- duração em turnos
- ação aplicada ao relatório de combate
- mensagem descritiva

Exemplos de efeitos:

- Burn (aumenta dano)
- Sangrar (dano contínuo)
- Veneno (dano adicional)
- Cegueira (anula ataque)
- Desviar (bloqueia ataque)
- Proteção aumentada (aumenta defesa)

---

# Sistema de Armas

Cada personagem possui uma arma que influencia seus atributos.

A arma pode fornecer bônus em:

- ataque
***(futuramente outros atributos)***
---

# Relatórios de Combate

Durante cada rodada, o sistema gera dois relatórios:

AttackReport
Armazena:

* dano causado
* multiplicador crítico
* efeitos aplicados

DefenseReport
Armazena:

* dano recebido
* defesa aplicada
* vida restante
* efeitos defensivos

Esses relatórios são usados para exibir as informações da batalha.

---

# Executando o projeto

Para iniciar uma batalha:

```
python app.py
```

O sistema irá solicitar que o jogador escolha um personagem.

Após a escolha, a batalha começará automaticamente contra um oponente aleatório.

---

# Tecnologias utilizadas

* Python(POO)

---

# Objetivo do projeto

Este projeto foi desenvolvido com o objetivo de praticar:

* organização de código
* arquitetura orientada a objetos
* reutilização de classes
* simulação de sistemas de combate
* modularização de projetos Python

---

# Licença

Projeto desenvolvido para fins educacionais.



