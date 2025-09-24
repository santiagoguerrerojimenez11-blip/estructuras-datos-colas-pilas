def resolver_laberinto(maze, s, t):
    R, C = len(maze), len(maze[0])
    en_rango = lambda r, c: 0 <= r < R and 0 <= c < C

    padres = {s: None}
    stack = [s]

    while stack:
        r, c = stack.pop()

        if (r, c) == t:  # reconstrucción del camino
            ruta = []
            while (r, c) is not None:
                ruta.append((r, c))
                padre = padres[(r, c)]
                if padre is None:
                    break
                r, c = padre
            return ruta[::-1]

        for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):
            nr, nc = r + dr, c + dc
            if en_rango(nr, nc) and maze[nr][nc] == 0 and (nr, nc) not in padres:
                padres[(nr, nc)] = (r, c)
                stack.append((nr, nc))

    return None


def imprimir_laberinto(maze, ruta=None):
    ruta = set(ruta or [])
    for i, fila in enumerate(maze):
        linea = []
        for j, celda in enumerate(fila):
            if (i, j) in ruta:
                linea.append(".")   # marca el camino
            else:
                linea.append("#" if celda == 1 else " ")
        print("".join(linea))


if __name__ == "__main__":
    lab = [
        [0,0,1,0,0],
        [1,0,1,0,1],
        [0,0,0,0,0],
        [0,1,1,1,0],
        [0,0,0,1,0]
    ]
    inicio, fin = (0,0), (4,4)

    camino = resolver_laberinto(lab, inicio, fin)
    if camino:
        print("Camino encontrado:", camino)
        imprimir_laberinto(lab, camino)
    else:
        print("No existe un camino hasta la salida")
