from collections import deque

def round_robin(procesos, quantum):
    q = deque(procesos)  # [(id, rafaga)]
    tiempo, secuencia = 0, []
    while q:
        pid, rafaga = q.popleft()
        uso = min(rafaga, quantum)
        tiempo += uso
        secuencia.append(pid)
        if rafaga > quantum:
            q.append((pid, rafaga - quantum))
    return secuencia, tiempo

procs = [("P1", 5), ("P2", 3), ("P3", 8)]
print(round_robin(procs, quantum=2))  # (orden de ejecución, tiempo total consumido)
