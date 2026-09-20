# =============================================================
# NÃO ALTERE ESTA PARTE
# =============================================================

import math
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
# NÃO ALTERE ESTA PARTE
# =============================================================

entrada = input().strip().split(";")

operacao = entrada[0]
caminho = entrada[1:]

if operacao == "g":
    print(g(caminho))

elif operacao == "h":
    print(h(caminho))

elif operacao == "uniforme":
    print(f_uniforme(caminho))

elif operacao == "greedy":
    print(f_greedy(caminho))

elif operacao == "astar":
    print(f_astar(caminho))

# =============================================================
# FIM DA PARTE QUE NÃO DEVE SER ALTERADA
# =============================================================
