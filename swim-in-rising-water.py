# swim in rising water
# https://neetcode.io/problems/swim-in-rising-water/question
# code by aveia@github
# starred

class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        from collections import defaultdict
        import heapq as hq

        def neighbors(i, j):
            return list(
                filter(lambda p: (0 <= p[0] < n) and (0 <= p[1] < n),
                    [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]))

        def adj(i, j, l):
            res = []
            for a, b in neighbors(i, j):
                d = max(0, max(grid[i][j], grid[a][b]) - l)
                res.append((a, b, d))
            return res

        infinity = float('inf')
        n = len(grid)
        dist = defaultdict(lambda: infinity)
        heap = [(0, 0, 0, 0)]

        while heap:
            d, i, j, l = hq.heappop(heap)

            if (i, j) == (n - 1, n - 1):
                return d

            if d < dist[(i, j)]:
                dist[(i, j)] = d
            else:
                continue

            for a, b, d_adj in adj(i, j, l):
                node = (d + d_adj, a, b, l + d_adj)
                hq.heappush(heap, node)

        return -1
