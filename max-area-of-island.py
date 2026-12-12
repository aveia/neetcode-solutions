# max area of island
# https://neetcode.io/problems/max-area-of-island/question
# code by aveia@github

class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])

        def area(i, j):
            nonlocal grid
            if not (0 <= i < n and 0 <= j < m) or not grid[i][j]:
                return 0

            grid[i][j] = 0
            return 1 + area(i + 1, j) + area(i - 1, j) + area(i, j + 1) + area(i, j - 1)

        mx = 0
        for i in range(n):
            for j in range(m):
                mx = max(mx, area(i, j))

        return mx
