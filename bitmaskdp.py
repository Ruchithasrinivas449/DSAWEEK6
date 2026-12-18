def min_visit_cost(cost):
    n = len(cost)

    if n == 0:
        return 0

    full_mask = (1 << n) - 1
    infinity = float("inf")

    # dp[mask][last] is the cheapest cost to visit mask,
    # finishing at item last.
    dp = [[infinity] * n for _ in range(1 << n)]
    dp[1][0] = 0

    for mask in range(1 << n):
        for last in range(n):
            if dp[mask][last] == infinity:
                continue

            for nxt in range(n):
                if mask & (1 << nxt):
                    continue

                new_mask = mask | (1 << nxt)
                new_cost = dp[mask][last] + cost[last][nxt]
                dp[new_mask][nxt] = min(dp[new_mask][nxt], new_cost)

    return min(dp[full_mask])