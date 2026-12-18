import heapq


def dijkstra(n, edges, start):
    graph = [[] for _ in range(n)]

    for u, v, weight in edges:
        graph[u].append((v, weight))
        graph[v].append((u, weight))  # Remove this line for a directed graph.

    infinity = float("inf")
    distance = [infinity] * n
    distance[start] = 0

    heap = [(0, start)]

    while heap:
        current_distance, node = heapq.heappop(heap)

        if current_distance != distance[node]:
            continue

        for neighbor, weight in graph[node]:
            new_distance = current_distance + weight

            if new_distance < distance[neighbor]:
                distance[neighbor] = new_distance
                heapq.heappush(heap, (new_distance, neighbor))

    return distance