class Solution:
    def minimumTotal(self, triangle):

        n = len(triangle)
        dp = [[None] * n for _ in range(n)]

        def func(i, j):

            if i == n - 1:
                return triangle[i][j]

            if dp[i][j] is not None:
                return dp[i][j]

            down = func(i + 1, j)
            diagonal = func(i + 1, j + 1)

            dp[i][j] = triangle[i][j] + min(down, diagonal)

            return dp[i][j]

        return func(0, 0)