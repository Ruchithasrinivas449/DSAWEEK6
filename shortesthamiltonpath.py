def shortest_hamiltonian_path(n, edges):
    MOD = 10**9 + 7
    INF = float("inf")

    graph = [[] for _ in range(n)]

    for u, v, weight in edges:
        graph[u].append((v, weight))

    # dp[mask][node] = shortest cost to reach node
    # after visiting all nodes in mask.
    dp = [[INF] * n for _ in range(1 << n)]
    dp[1][0] = 0  # Start at node 0.

    for mask in range(1 << n):
        if not (mask & 1):
            continue

        for node in range(n):
            if dp[mask][node] == INF:
                continue

            for neighbor, weight in graph[node]:
                if mask & (1 << neighbor):
                    continue

                next_mask = mask | (1 << neighbor)
                new_cost = dp[mask][node] + weight

                if new_cost < dp[next_mask][neighbor]:
                    dp[next_mask][neighbor] = new_cost

    answer = dp[(1 << n) - 1][n - 1]

    return -1 if answer == INF else answer