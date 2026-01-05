import sys
sys.setrecursionlimit(10**7)

def solve():
    input = sys.stdin.readline
    n = int(input())

    graph = [[] for _ in range(n + 1)]
    total = 0

    for _ in range(n - 1):
        u, v, w = map(int, input().split())
        graph[u].append((v, w))
        graph[v].append((u, w))
        total += w

    # =====================================
    # 1. CARI LINTASAN PERTAMA (DIAMETER)
    # =====================================
    parent = [-1] * (n + 1)
    dist = [0] * (n + 1)

    def dfs1(u, p):
        for v, w in graph[u]:
            if v == p:
                continue
            parent[v] = u
            dist[v] = dist[u] + w
            dfs1(v, u)

    dfs1(1, -1)
    A = max(range(1, n + 1), key=lambda x: dist[x])

    parent = [-1] * (n + 1)
    dist = [0] * (n + 1)
    dfs1(A, -1)
    B = max(range(1, n + 1), key=lambda x: dist[x])

    diameter_len = dist[B]

    # Simpan edge pada lintasan pertama
    used_edges = set()
    x = B
    while parent[x] != -1:
        p = parent[x]
        used_edges.add((min(x, p), max(x, p)))
        x = p

    # =====================================
    # 2. CARI LINTASAN KEDUA (TANPA EDGE OVERLAP)
    # =====================================
    visited = [False] * (n + 1)

    def dfs2(u, p):
        best = 0
        for v, w in graph[u]:
            edge = (min(u, v), max(u, v))
            if v == p:
                continue
            if edge in used_edges:
                continue
            best = max(best, dfs2(v, u) + w)
        return best

    second = 0
    for i in range(1, n + 1):
        second = max(second, dfs2(i, -1))

    # =====================================
    # 3. HITUNG JAWABAN
    # =====================================
    print(2 * total - (diameter_len + second))


if __name__ == "__main__":
    solve()
