import numpy as np


def load_graph_and_cycle(graph_file="graph.txt", cycle_file="cycle.txt"):
    with open(graph_file, "r") as f:
        n, m = map(int, f.readline().split())

        if not (1 <= n < 1001):
            raise ValueError("Число вершин n должно быть меньше 1001")
        if not (0 <= m <= n * n):
            raise ValueError("Число рёбер m должно быть в пределах [0, n^2]")

        adj = np.zeros((n, n), dtype=int)
        for _ in range(m):
            u, v = map(int, f.readline().split())
            adj[u, v] = 1
            adj[v, u] = 1

    with open(cycle_file, "r") as f:
        cycle = list(map(int, f.read().split()))

    return adj, cycle
