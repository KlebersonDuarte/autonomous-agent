"""
O mundo onde o agente autônomo vive: uma grade (grid) com paredes, um
pacote para pegar e uma base para entregar.

Este módulo só conhece as regras físicas do ambiente (o que é parede, o que
significa "pegar" ou "entregar"). Ele não decide nada — não sabe para onde
ir nem por quê. Isso é trabalho do agente (veja agent.py).
"""

# '#' = parede, '.' = chão livre. As posições iniciais do agente e do
# pacote ficam em AGENT_START / PACKAGE_START abaixo, não fixas no mapa —
# assim o render() consegue desenhar a posição *atual* de cada um a cada
# passo, sem deixar marcador fantasma para trás quando o agente se move
# (esse era um bug: com 'A' fixo no texto do mapa, a letra nunca era apagada
# quando o agente saía daquela célula).
LAYOUT = [
    "##########",
    "#...#....#",
    "#..##....#",
    "#........#",
    "###..###.#",
    "#........#",
    "#........#",
    "##########",
]

AGENT_START = (1, 1)
PACKAGE_START = (2, 6)
BASE_POSITION = (1, 1)  # entregar = voltar para onde o agente começou

MOVES = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1),
}


class GridWorld:
    def __init__(self):
        self.agent_pos = AGENT_START
        self.package_pos = PACKAGE_START
        self.base_pos = BASE_POSITION
        self.has_package = False

    def is_wall(self, position):
        row, col = position
        if not (0 <= row < len(LAYOUT)) or not (0 <= col < len(LAYOUT[0])):
            return True
        return LAYOUT[row][col] == "#"

    def observe(self):
        """O que o agente consegue perceber do mundo neste instante."""
        return {
            "agent_pos": self.agent_pos,
            "package_pos": self.package_pos,
            "base_pos": self.base_pos,
            "has_package": self.has_package,
        }

    def move(self, direction):
        """Tenta mover o agente numa direção. Retorna False sem mover nada
        se houver uma parede no caminho."""
        d_row, d_col = MOVES[direction]
        new_pos = (self.agent_pos[0] + d_row, self.agent_pos[1] + d_col)

        if self.is_wall(new_pos):
            return False

        self.agent_pos = new_pos
        return True

    def pickup(self):
        """Só funciona se o agente estiver exatamente sobre o pacote."""
        self.has_package = self.agent_pos == self.package_pos
        return self.has_package

    def deliver(self):
        """Só funciona se o agente estiver na base E estiver carregando o
        pacote."""
        delivered = self.agent_pos == self.base_pos and self.has_package
        if delivered:
            self.has_package = False
        return delivered

    def render(self):
        board = [list(row) for row in LAYOUT]

        row, col = self.agent_pos
        board[row][col] = "A"

        if not self.has_package:
            p_row, p_col = self.package_pos
            board[p_row][p_col] = "P"

        print("\n".join("".join(row) for row in board))
        print()
