from collections import deque

def bfs(grafo, inicio):
    visitados, orden = set([inicio]), []
    q = deque([inicio])
    while q:
        u = q.popleft()
        orden.append(u)
        for v in grafo.get(u, []):
            if v not in visitados:
                visitados.add(v)
                q.append(v)
    return orden

grafo = {"A":["B","C"], "B":["D","E"], "C":["F"], "D":[], "E":["F"], "F":[]}
print(bfs(grafo, "A"))  
