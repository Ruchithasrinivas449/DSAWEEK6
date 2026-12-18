def minimum_merge_cost(values):
    n = len(values)

    if n <= 1:
        return 0

    prefix = [0] * (n + 1)

    for i, value in enumerate(values):
        prefix[i + 1] = prefix[i] + value

    def range_sum(left, right):
        return prefix[right + 1] - prefix[left]

    dp = [[0] * n for _ in range(n)]

    for length in range(2, n + 1):
        for left in range(n - length + 1):
            right = left + length - 1
            dp[left][right] = float("inf")

            for split in range(left, right):
                cost = (
                    dp[left][split]
                    + dp[split + 1][right]
                    + range_sum(left, right)
                )
                dp[left][right] = min(dp[left][right], cost)

    return dp[0][n - 1]