# islands and treasure
# https://neetcode.io/problems/islands-and-treasure/question
# code by aveia@github

class Solution:
    def islandsAndTreasure(self, grid: list[list[int]]) -> None:
        from collections import deque

        n, m = len(grid), len(grid[0])

        def neighbors(i, j):
            for a, b in [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]:
                if 0 <= a < n and 0 <= b < m and grid[a][b] != -1:
                    yield (a, b)

        def bfs(sources):
            nonlocal grid

            queue = deque(sources)
            added = set()

            while queue:
                a, b = queue.popleft()
                d = grid[a][b]

                for x, y in neighbors(a, b):
                    if (x, y) not in added and d + 1 < grid[x][y]:
                        grid[x][y] = d + 1
                        added.add((x, y))
                        queue.append((x, y))

        sources = []
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 0:
                    sources.append((i, j))

        bfs(sources)
