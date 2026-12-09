import heapq

def dijkstra(graph, source):
    dist = {node: float('inf') for node in graph}
    dist[source] = 0
    pq = [(0, source)]

    while pq:
        current_dist, u = heapq.heappop(pq)

        if current_dist > dist[u]:
            continue

        for v, weight in graph[u]:
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                heapq.heappush(pq, (dist[v], v))

    return dist

graph = {
    'A': [('B', 2), ('G', 6)],
    'B': [('A', 2), ('C',7), ('E', 2)],
    'C': [('B', 7), ('D', 3), ('F', 3)],
    'D': [('C', 3), ('H', 2)],
    'E': [('G', 1), ('B', 2), ('F', 2)],
    'F': [('C', 3), ('E', 2),('H',2)],
    'G': [('A',6),('E',1),('H',4)],
    'H': [('G',4),('F',2),('D',2)]
}

print(dijkstra(graph, 'A'))