def tree_distance_sums(n, edges):
    graph = [[] for _ in range(n)]

    for u, v in edges:
        u -= 1
        v -= 1
        graph[u].append(v)
        graph[v].append(u)

    parent = [-1] * n
    order = [0]

    # Build a traversal order and parent array.
    for node in order:
        for neighbor in graph[node]:
            if neighbor == parent[node]:
                continue

            parent[neighbor] = node
            order.append(neighbor)

    subtree_size = [1] * n
    distance_sum = [0] * n

    # Calculate subtree sizes and distance sum for root 0.
    for node in reversed(order):
        if parent[node] != -1:
            p = parent[node]
            subtree_size[p] += subtree_size[node]
            distance_sum[p] += distance_sum[node] + subtree_size[node]

    # Reroot the answer from each parent to its child.
    for node in order[1:]:
        p = parent[node]
        distance_sum[node] = (
            distance_sum[p] + n - 2 * subtree_size[node]
        )

    return distance_sum


n = int(input())
edges = [tuple(map(int, input().split())) for _ in range(n - 1)]

print(*tree_distance_sums(n, edges))