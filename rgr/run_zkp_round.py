import hashlib
import secrets
import numpy as np
from load_graph_and_cycle import load_graph_and_cycle


def commit_value(val: int):
    salt = secrets.token_hex(8)
    digest = hashlib.sha256(f"{val}:{salt}".encode()).hexdigest()
    return digest, salt


def check_commit(val: int, salt: str, digest: str) -> bool:
    return hashlib.sha256(f"{val}:{salt}".encode()).hexdigest() == digest


def run_zkp_round(G: np.ndarray, secret_cycle: list, challenge: int = None):
    n = G.shape[0]

    perm = list(np.random.permutation(n))

    H = np.zeros((n, n), dtype=int)
    for i in range(n):
        for j in range(n):
            H[perm[i], perm[j]] = G[i, j]

    commits = [[None] * n for _ in range(n)]
    salts = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            commits[i][j], salts[i][j] = commit_value(int(H[i, j]))

    # H[0, 4] ^= 1

    if challenge is None:
        challenge = secrets.randbelow(2)

    if challenge == 0:
        for i in range(n):
            for j in range(n):
                if not check_commit(int(H[i, j]), salts[i][j], commits[i][j]):
                    return False, "Не сошёлся хэш"
                if int(H[perm[i], perm[j]]) != int(G[i, j]):
                    return False, "Матрица H не совпадает с перестановкой графа G"
        return True, "b=0: все сошлось"
    else:
        h_cycle = [perm[v] for v in secret_cycle]
        if len(h_cycle) != n or len(set(h_cycle)) != n:
            return False, "b=1: цикл не посещает каждую вершину ровно один раз"

        for idx in range(n):
            u = h_cycle[idx]
            v = h_cycle[(idx + 1) % n]

            if not check_commit(int(H[u, v]), salts[u][v], commits[u][v]):
                return False, f"b=1: не сошёлся хэш для ребра ({u}, {v})"
            if not check_commit(int(H[v, u]), salts[v][u], commits[v][u]):
                return False, f"b=1: не сошёлся хэш для обратного ребра ({v}, {u})"
            if H[u, v] != 1 or H[v, u] != 1:
                return False, f"b=1: ребро ({u}, {v}) отсутствует в графе H"

        return (
            True,
            f"b=1: цикл {h_cycle} -> {h_cycle[0]} подтверждён.",
        )


adj, cycle = load_graph_and_cycle()
n = adj.shape[0]
# fake_cycle = list(np.random.permutation(n))
for r in range(1, 10):
    ok, msg = run_zkp_round(adj, cycle)
    print(f"Раунд {r}: {'OK' if ok else 'FAIL'} | {msg}")
