"""
Demonstração de agente autônomo: perceber -> planejar -> agir -> lembrar.

Missão: pegar o pacote (P) e entregar na base (posição inicial do agente).
A cada passo, o agente observa o mundo, decide o que fazer (planejando uma
rota com BFS quando precisa se mover) e executa a ação.

Execute com:
    python main.py
"""

from collections import Counter

from world import GridWorld
from agent import AutonomousAgent, ACTION_DELIVER

MAX_STEPS = 100


def main():
    world = GridWorld()
    agent = AutonomousAgent()

    for step in range(1, MAX_STEPS + 1):
        world.render()

        action, success = agent.run_step(world)
        print(f"Passo {step}: ação = {action:8s} | sucesso = {success}\n")

        if action == ACTION_DELIVER and success:
            print("Objetivo concluído! Pacote entregue na base.\n")
            break
    else:
        print("Limite de passos atingido sem concluir a entrega.\n")

    action_counts = Counter(entry["action"] for entry in agent.memory)
    print(f"Total de passos guardados na memória: {len(agent.memory)}")
    print(f"Resumo das ações tomadas: {dict(action_counts)}")


if __name__ == "__main__":
    main()
