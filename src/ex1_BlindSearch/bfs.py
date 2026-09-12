# =============================================================
# BIBLIOTECAS
#
# A estrutura deque já está importada e pode ser utilizada
# para implementar a fila da Busca em Largura.
#
# Seu uso é opcional.
# =============================================================

from collections import deque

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
# Implemente a Busca em Largura (BFS).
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

def bfs(inicio, objetivo):
    infinito = 1e9+7

    distancias = {} # dicionario de distancias para podar candidatos na fronteira
    # inicializar distancias
    for cidade in cidades:
        distancias[cidade] = infinito

    pai = {} # pai na arvore de busca para reconstruir caminho

    # condicoes iniciais do algoritmo
    distancias[inicio] = 0
    pai[inicio] = inicio
    fronteira = deque([inicio])

    #grafo eh conexo entao sabemos que caminho existe!
    while distancias[objetivo] == infinito: #enquanto distancia eh infinito, nao achamos caminho!

        assert(len(fronteira) > 0) #se fronteira estiver vazia, eh porque erramos feio em algum lugar...

        no = fronteira.popleft() #tiramos primeiro no da deque
        #print(f"tirei da fronteira {no}")

        for vizinho in grafo[no]:
            if distancias[vizinho] == infinito: #descobrimos no novo!!
                #print(f"coloquei na fonteira {vizinho} com pai {no}")
                distancias[vizinho] = distancias[no] + 1
                pai[vizinho] = no
                fronteira.append(vizinho) #colocamos no final da deque

    caminho = [objetivo] #comecamos caminho no objetivo
    no_atual = objetivo # e vamos subindo pelo pai ate o inicio
    while no_atual != inicio:
        no_atual = pai[no_atual]
        caminho.append(no_atual)

    caminho.reverse() #invertemos para ter caminho que comeca no inicio
    return caminho

# =============================================================
# NÃO ALTERE O CÓDIGO ABAIXO
# =============================================================

for cidade in grafo:
    grafo[cidade] = sorted(grafo[cidade])

inicio, objetivo = input().strip().split(";")

caminho = bfs(inicio, objetivo)

print(caminho)