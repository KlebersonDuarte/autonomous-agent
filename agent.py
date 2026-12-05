"""
O agente autônomo: o ciclo clássico de percepção -> planejamento -> ação,
mais uma memória do que já fez.

Diferente do Projeto 02 (Q-Learning), este agente não aprende por tentativa
e erro — ele *planeja* explicitamente usando busca em largura (BFS) sobre o
mapa, porque aqui o agente já conhece o mundo (sabe onde estão as paredes,
o pacote e a base). É a diferença entre "aprender por experiência" e
"raciocinar com um modelo conhecido do ambiente" — duas abordagens bem
diferentes de IA, ambas legítimas dependendo do problema.
"""

from collections import deque

from world import MOVES

ACTION_PICKUP = "pickup"
ACTION_DELIVER = "deliver"
ACTION_STUCK = "stuck"


def find_path(world, start, goal):
    """Busca em largura (BFS): encontra o caminho mais curto de `start` até
    `goal` andando só por células livres. Retorna uma lista de direções
    ('up'/'down'/'left'/'right') a seguir, ou [] se não houver caminho.

    BFS garante o caminho mais curto (em número de passos) porque explora
    o mapa "em camadas": primeiro todas as células a 1 passo de distância,
    depois todas a 2 passos, e assim por diante — a primeira vez que
    `goal` é encontrado, é necessariamente pelo caminho mais curto.
    """
    frontier = deque([(start, [])])
    visited = {start}

    while frontier:
        position, route = frontier.popleft()

        if position == goal:
            return route

        row, col = position
        for direction, (d_row, d_col) in MOVES.items():
            next_pos = (row + d_row, col + d_col)

            if next_pos in visited or world.is_wall(next_pos):
                continue

            visited.add(next_pos)
            frontier.append((next_pos, route + [direction]))

    return []


class AutonomousAgent:
    def __init__(self):
        # Histórico de tudo que o agente percebeu e fez — é isso que dá ao
        # agente uma noção do próprio passado, mesmo que aqui ele não seja
        # usado para decidir (dá para imaginar, por exemplo, detectar que o
        # agente está "preso" se as últimas N ações falharem sempre).
        self.memory = []

    def perceive(self, world):
        return world.observe()

    def decide(self, world, observation):
        """Planejamento: decide qual ação tomar dado o que foi percebido.

        Regra: se ainda não tem o pacote, o objetivo é o pacote; se já tem,
        o objetivo é a base. Se já está no objetivo, executa a ação
        correspondente (pegar/entregar); senão, planeja uma rota até lá e
        dá o primeiro passo dela (replanejando a cada chamada — uma
        estratégia simples e robusta: mesmo que algo no mundo mude, o
        agente nunca segue um plano desatualizado por mais de um passo).
        """
        target = (
            observation["base_pos"]
            if observation["has_package"]
            else observation["package_pos"]
        )
        position = observation["agent_pos"]

        if position == target:
            return ACTION_DELIVER if observation["has_package"] else ACTION_PICKUP

        route = find_path(world, position, target)
        return route[0] if route else ACTION_STUCK

    def act(self, world, action):
        if action == ACTION_PICKUP:
            return world.pickup()
        if action == ACTION_DELIVER:
            return world.deliver()
        if action == ACTION_STUCK:
            return False
        return world.move(action)

    def run_step(self, world):
        """Um ciclo completo: perceber, decidir, agir, e guardar tudo na
        memória. Retorna (ação escolhida, se deu certo)."""
        observation = self.perceive(world)
        action = self.decide(world, observation)
        success = self.act(world, action)

        self.memory.append(
            {"observation": observation, "action": action, "success": success}
        )

        return action, success
