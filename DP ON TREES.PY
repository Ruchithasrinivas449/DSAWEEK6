def max_independent_set(n, weights, edges):
    graph = [[] for _ in range(n)]

    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    # dp[node][0]: best total if we do not choose this node
    # dp[node][1]: best total if we choose this node
    dp = [[0, 0] for _ in range(n)]

    def dfs(node, parent):
        dp[node][0] = 0
        dp[node][1] = weights[node]

        for child in graph[node]:
            if child == parent:
                continue

            dfs(child, node)
            dp[node][0] += max(dp[child][0], dp[child][1])
            dp[node][1] += dp[child][0]

    dfs(0, -1)
    return max(dp[0])