# =============================================================
# NÃO ALTERE ESTA PARTE
# =============================================================

import math
import heapq
import numpy as np
import scipy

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

coordenadas = {
    "Arad": (10.0, 229.280656),
    "Bucharest": (402.254911, 138.348101),
    "Craiova": (268.022288, 43.355012),
    "Drobeta": (152.751116, 10.0),
    "Eforie": (603.934720, 159.480450),
    "Fagaras": (239.187955, 272.251677),
    "Giurgiu": (394.680201, 48.667424),
    "Hirsova": (557.882190, 232.110777),
    "Iasi": (424.789076, 379.541745),
    "Lugoj": (136.537755, 153.433840),
    "Mehadia": (151.186107, 84.983670),
    "Neamt": (337.958833, 384.973957),
    "Oradea": (64.405446, 353.677490),
    "Pitesti": (308.278118, 175.352997),
    "Rimnicu Vilcea": (211.311321, 177.890755),
    "Sibiu": (150.0, 229.280656),
    "Timisoara": (32.956383, 113.535226),
    "Urziceni": (468.835630, 191.187555),
    "Vaslui": (501.855718, 329.295027),
    "Zerind": (13.484476, 304.199668)
}

h_bucharest = {
    "Arad": 366,
    "Bucharest": 0,
    "Craiova": 160,
    "Drobeta": 242,
    "Eforie": 161,
    "Fagaras": 176,
    "Giurgiu": 77,
    "Hirsova": 151,
    "Iasi": 226,
    "Lugoj": 244,
    "Mehadia": 241,
    "Neamt": 234,
    "Oradea": 380,
    "Pitesti": 100,
    "Rimnicu Vilcea": 193,
    "Sibiu": 253,
    "Timisoara": 329,
    "Urziceni": 80,
    "Vaslui": 199,
    "Zerind": 374
}

def custo_h(cidade):
    return h_bucharest[cidade]

# =============================================================
# FIM DA PARTE QUE NÃO DEVE SER ALTERADA
# =============================================================


# =============================================================
# COLE AQUI AS FUNÇÕES DO EXERCÍCIO ANTERIOR
# =============================================================

def custo_g(cidade1, cidade2):
    x1, y1 = coordenadas[cidade1]
    x2, y2 = coordenadas[cidade2]
    dist_float = math.sqrt( (x1-x2)**2 + (y1-y2)**2 )
    return int(dist_float + 0.5)

def h(caminho):
    cidade_atual = caminho[-1]
    return custo_h(cidade_atual)

def g(caminho):
    n = len(caminho)
    cidade_anterior = caminho[0]
    custo_acumulado = 0
    for i in range(1, n):
        custo_acumulado += custo_g(cidade_anterior, caminho[i])
        cidade_anterior = caminho[i]
    return custo_acumulado

def f_uniforme(caminho):
    return g(caminho)

def f_greedy(caminho):
    return h(caminho)

def f_astar(caminho):
    return g(caminho) + h(caminho)

# =============================================================
# IMPLEMENTE A BUSCA
# =============================================================

def best_first_search(inicio, objetivo, f):
    custo = {}
    caminho = {}
    inf = 10**9+7

    #caso base
    caminho[inicio] = [inicio]
    custo[inicio] = f(caminho[inicio])

    #inicializar fronteira (min-heap)
    #fronteira vazia causa erro no heapq.heappush => por isso inseri um elemento que nunca vai ser removido para ela nunca ficar vazia
    fronteira = [(custo[inicio], caminho[inicio]), (inf, [])] # (prioridade, caminho correspondente)

    while True: #grafo eh conexo entao sabemos que caminho existe!
        custo_no, caminho_no = heapq.heappop(fronteira) #pegamos no com menor valor de f da fronteira

        no = caminho_no[-1]
        custo[no] = custo_no
        caminho[no] = caminho_no #criamos caminhos apenas quando no eh tirado da fronteira!!!
        print(f"ATUALIZA {no}   caminho={caminho[no]}   custo={custo_no}")

        if no == objetivo:
            return caminho[objetivo], custo[objetivo]

        for vizinho in grafo[no]:
            caminho_vizinho = caminho[no] + [vizinho]
            custo_vizinho = f(caminho_vizinho)
            assert(fronteira is not None)
            heapq.heappush(fronteira, (custo_vizinho, caminho_vizinho))

# =============================================================
# NÃO ALTERE ESTA PARTE
# =============================================================

def busca_gulosa(inicio, objetivo):

    caminho, custo = best_first_search(
        inicio,
        objetivo,
        f_greedy
    )

    return caminho, custo


def busca_astar(inicio, objetivo):

    caminho, custo = best_first_search(
        inicio,
        objetivo,
        f_astar
    )

    return caminho, custo


entrada = input().strip().split(";")

tipo_busca = entrada[0]
inicio = entrada[1]
objetivo = entrada[2]

if tipo_busca == "greedy":
    caminho, custo = busca_gulosa(
        inicio,
        objetivo
    )

elif tipo_busca == "astar":
    caminho, custo = busca_astar(
        inicio,
        objetivo
    )

print(caminho)
print(custo)

# =============================================================
# FIM DA PARTE QUE NÃO DEVE SER ALTERADA
# =============================================================