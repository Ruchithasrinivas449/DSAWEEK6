class Solution:
    def maxCoins(self, nums):
        # Add virtual balloons at both ends.
        balloons = [1] + nums + [1]
        n = len(balloons)

        # dp[left][right] is the best score for bursting
        # every balloon strictly between left and right.
        dp = [[0] * n for _ in range(n)]

        for length in range(2, n):
            for left in range(n - length):
                right = left + length

                for last in range(left + 1, right):
                    coins = (
                        balloons[left] * balloons[last] * balloons[right]
                        + dp[left][last]
                        + dp[last][right]
                    )
                    dp[left][right] = max(dp[left][right], coins)

        return dp[0][n - 1]