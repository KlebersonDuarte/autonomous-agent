# Autonomous Agent (percepção, planejamento e memória)

Um agente que precisa buscar um pacote e entregá-lo numa base, navegando por
um mapa com paredes. Diferente do projeto **Q-Learning** (que aprende por
tentativa e erro), este agente já conhece as regras do mundo e usa isso para
**planejar** o caminho antes de agir.

## Estrutura

```text
autonomous-agent/
├── main.py     # roda a missão e imprime cada passo
├── world.py    # o mapa: paredes, posições, regras de mover/pegar/entregar
├── agent.py    # o agente: percepção, planejamento (BFS) e memória
└── README.md
```

## Executar

```bash
python main.py
```

## O ciclo do agente

A cada passo, o agente repete o mesmo ciclo clássico de agentes autônomos:

```text
percepção  →  planejamento  →  ação  →  memória
```

1. **Percepção** (`perceive`): observa sua posição, se está carregando o
   pacote, e onde ficam o pacote e a base.
2. **Planejamento** (`decide`): se já está no alvo (pacote ou base,
   dependendo se já pegou o pacote), decide pegar ou entregar. Senão, busca
   uma rota até lá com **busca em largura (BFS)** e dá o primeiro passo
   dela — replanejando a cada chamada, em vez de seguir um plano fixo do
   início ao fim.
3. **Ação** (`act`): executa a decisão sobre o mundo (mover, pegar ou
   entregar).
4. **Memória** (`self.memory`): guarda o que foi observado, decidido e o
   resultado — um histórico completo da missão.

## Por que BFS?

Busca em largura garante o caminho **mais curto** até o alvo: ela explora o
mapa em camadas (primeiro tudo que está a 1 passo, depois a 2 passos, etc.),
então a primeira vez que encontra o destino já é pelo caminho mais curto
possível. Para mapas pequenos como este, é simples, rápido e sempre correto.

## Limitações propositais

Este agente é deliberadamente simples, e vale a pena notar o que ele *não*
faz — são boas próximas etapas:

- Ele **conhece o mapa inteiro** de antemão (não precisa explorar para
  descobrir onde estão as paredes). Um agente mais realista perceberia o
  mundo aos poucos, só o que está ao seu redor.
- A memória é guardada mas **não influencia decisões futuras** — seria um
  bom exercício usá-la para, por exemplo, detectar que o agente está
  "preso" (mesma ação falhando repetidamente) e reagir a isso.
- Só existe uma missão fixa (um pacote, uma base). Generalizar para várias
  entregas em sequência é um próximo passo natural.

## Depois deste projeto

O projeto **AI Agent with Tools** retoma essa mesma ideia de planejamento +
memória, mas trocando "mover-se num mapa" por "escolher qual ferramenta
usar" — a base conceitual de agentes de IA modernos que usam um LLM para
decidir quando chamar uma calculadora, buscar informação ou executar uma
ação.
