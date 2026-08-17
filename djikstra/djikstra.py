INF = float("inf")
def dijkstra(graph, src):
    n = len(graph)
    dist = [INF] * n
    visited = [False] * n
    dist[src] = 0
    for _ in range(n):
        u = min((v for v in range(n) if not visited[v]), key=lambda v: dist[v])
        if dist[u] == INF:
            break
        visited[u] = True
        for v in range(n):
            if graph[u][v] and not visited[v]:
                if dist[u] + graph[u][v] < dist[v]:
                    dist[v] = dist[u] + graph[u][v]

    return dist

if __name__ == "__main__":
    graph = [
        [0, 4, 0, 0, 8],
        [4, 0, 8, 0, 11],
        [0, 8, 0, 7, 0],
        [0, 0, 7, 0, 9],
        [8, 11, 0, 9, 0],
    ]

    dist = dijkstra(graph, 0)
    for i, d in enumerate(dist):
        print(f"0 -> {i} : {d}")
