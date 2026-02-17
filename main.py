from collections import deque


def breadcrumb(grafo, parents, cursor):
    for i in grafo[cursor]:
        if not i in parents:
            parents[i] = cursor


def breadcrumb_way(parents, start, end):
    way = []
    while end != start:
        way.append(end)
        end = parents[end]
    way.append(start)
    return way[::-1]


def best_way(start, grafo):
    fila_de_pesquisa = deque()
    fila_de_pesquisa += grafo[start]
    verificados = []
    parents = {}
    breadcrumb(grafo, parents, start)
    while fila_de_pesquisa:
        cursor = fila_de_pesquisa.popleft()
        if not cursor in verificados:
            if cursor == "B":
                way = breadcrumb_way(parents, "A", "B")
                return way
            else:
                fila_de_pesquisa += grafo[cursor]
                breadcrumb(grafo, parents, cursor)
                verificados.append(cursor)

    return False


grafo = {}
grafo["A"] = ["P1", "P3"]
grafo["P1"] = ["P2"]
grafo["P2"] = ["B"]
grafo["P3"] = ["P4", "P5"]
grafo["P4"] = ["P2"]
grafo["P5"] = ["P2"]

print(best_way("A", grafo))
