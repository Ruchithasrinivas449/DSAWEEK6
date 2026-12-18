class Solution:
    def minCut(self, s):
        n = len(s)

        if n == 0:
            return 0

        # palindrome[left][right] tells whether s[left:right + 1]
        # is a palindrome.
        palindrome = [[False] * n for _ in range(n)]

        for right in range(n):
            for left in range(right + 1):
                if s[left] == s[right] and (
                    right - left <= 2 or palindrome[left + 1][right - 1]
                ):
                    palindrome[left][right] = True

        # cuts[i] is the minimum cuts needed for s[:i].
        cuts = [0] * (n + 1)

        for end in range(1, n + 1):
            cuts[end] = end - 1

            for start in range(end):
                if palindrome[start][end - 1]:
                    cuts[end] = min(cuts[end], cuts[start] + 1)

        return cuts[n]