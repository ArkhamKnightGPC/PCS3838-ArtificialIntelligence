# =============================================================
# BIBLIOTECAS
#
# Nenhuma biblioteca adicional é obrigatória para este exercício.
# A pilha pode ser implementada diretamente com uma lista Python.
# =============================================================


# =============================================================
# IMPLEMENTE AQUI
#
# Construa o grafo apresentado no enunciado.
#
# O grafo deve ser um dicionário em que cada cidade está
# associada a uma lista com suas cidades vizinhas.
#
# O exemplo abaixo contém apenas parte do grafo.
# Você deverá completar o dicionário com TODAS as demais cidades
# e conexões apresentadas na figura do enunciado.
#
# IMPORTANTE:
# - o grafo é não direcionado.
# =============================================================

grafo = {
    "Arad": ["Sibiu", "Timisoara", "Zerind"],
    "Bucharest": ["Fagaras", "Giurgiu", "Pitesti", "Urziceni"],
    "Craiova": ["Drobeta", "Pitesti", "Rimnicu Vilcea"],
    "Drobeta": ["Craiova", "Mehadia"],
    "Eforie": ["Hirsova"],
    "Fagaras": ["Bucharest", "Sibiu"],
    "Giurgiu": ["Bucharest"],
    "Hirsova": ["Eforie", "Urziceni"],
    "Iasi": ["Neamt", "Vaslui"],
    "Lugoj": ["Mehadia", "Timisoara"],
    "Mehadia": ["Drobeta", "Lugoj"],
    "Neamt": ["Iasi"],
    "Oradea": ["Sibiu", "Zerind"],
    "Pitesti": ["Bucharest", "Craiova", "Rimnicu Vilcea"],
    "Rimnicu Vilcea": ["Craiova", "Pitesti", "Sibiu"],
    "Sibiu": ["Arad", "Fagaras", "Oradea", "Rimnicu Vilcea"],
    "Timisoara": ["Arad", "Lugoj"],
    "Urziceni": ["Bucharest", "Hirsova", "Vaslui"],
    "Vaslui": ["Iasi", "Urziceni"],
    "Zerind": ["Arad", "Oradea"]
}

# =============================================================
# IMPLEMENTE AQUI
#
# Implemente a Busca em Profundidade (DFS).
#
# A função deve retornar:
#
#     caminho
#
# onde caminho é uma lista contendo as cidades desde o estado
# inicial até o objetivo.
#
# Exemplo:
#
#     ["Arad", "Sibiu", "Fagaras"]
# =============================================================

cidades = [
    "Arad", "Bucharest", "Craiova", "Drobeta", "Eforie",
    "Fagaras", "Giurgiu", "Hirsova", "Iasi", "Lugoj",
    "Mehadia", "Neamt", "Oradea", "Pitesti", "Rimnicu Vilcea",
    "Sibiu", "Timisoara", "Urziceni", "Vaslui", "Zerind"
]

def dfs(inicio, objetivo):

    pai = {}
    caminho = {}

    #caso base
    pai[inicio] = "ninguem"
    caminho["ninguem"] = []

    fronteira = [inicio]
    while True: #grafo eh conexo entao sabemos que caminho existe!
        no = fronteira.pop() #pegamos no mais profundo da fronteira
        caminho[no] = caminho[pai[no]] + [no] #criamos caminhos apenas quando no eh tirado da fronteira!!!

        if no == objetivo:
            return caminho[objetivo]

        for vizinho in grafo[no]:
            if vizinho not in caminho: #evita estados repetidos (versao graph-search do livro!!)
                fronteira.append(vizinho)
                pai[vizinho] = no

# =============================================================
# NÃO ALTERE O CÓDIGO ABAIXO
# =============================================================

for cidade in grafo:
    grafo[cidade] = sorted(grafo[cidade])

inicio, objetivo = input().strip().split(";")

caminho = dfs(inicio, objetivo)

print(caminho)