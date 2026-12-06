import numpy as np


def generate_graph(n, extra_edges, graph_file="graph.txt", cycle_file="cycle.txt"):
    adj = np.zeros((n, n), dtype=int)

    cycle = np.random.permutation(n)

    for i in range(n):
        u = cycle[i]
        v = cycle[(i + 1) % n]
        adj[u, v] = 1
        adj[v, u] = 1

    max_extra = n * (n - 1) // 2 - n
    extra_edges = min(max(0, extra_edges), max_extra)

    added = 0
    while added < extra_edges:
        u = np.random.randint(0, n)
        v = np.random.randint(0, n)
        if u != v and adj[u, v] == 0:
            adj[u, v] = 1
            adj[v, u] = 1
            added += 1

    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            if adj[i, j] == 1:
                edges.append((i, j))

    with open(graph_file, "w") as f:
        f.write(f"{n} {len(edges)}\n")
        for u, v in edges:
            f.write(f"{u} {v}\n")

    with open(cycle_file, "w") as f:
        f.write(" ".join(map(str, cycle)) + "\n")

    return adj, cycle, edges


adj, cycle, edges = generate_graph(n=100, extra_edges=3)

print("Цикл:", cycle)
print("Рёбер записано:", len(edges))
