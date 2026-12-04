class Solution:
    def minFallingPathSum(self, matrix):

        r = len(matrix)
        c = len(matrix[0])

        dp = [[None] * c for _ in range(r)]

        def func(i, j):

            if j < 0 or j >= c:
                return float('inf')

            if i == 0:
                return matrix[0][j]

            if dp[i][j] is not None:
                return dp[i][j]

            up = matrix[i][j] + func(i-1, j)
            left = matrix[i][j] + func(i-1, j-1)
            right = matrix[i][j] + func(i-1, j+1)

            dp[i][j] = min(up, left, right)

            return dp[i][j]

        mini = float('inf')

        for j in range(c):
            mini = min(mini, func(r-1, j))

        return mini