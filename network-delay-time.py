# network delay time
# https://neetcode.io/problems/network-delay-time/question
# code by aveia@github

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        import heapq as hq
        from collections import defaultdict
        infinity = float('inf')

        dist = defaultdict(lambda: infinity)
        adj_list = defaultdict(list)
        heap = [(0, k)]

        for i, j, w in times:
            adj_list[i].append((j, w))

        while heap:
            d, i = hq.heappop(heap)
            if d >= dist[i]:
                continue
            dist[i] = d

            for adj, w in adj_list[i]:
                if d + w < dist[adj]:
                    hq.heappush(heap, (d + w, adj))

        mx = max(dist.values())
        return -1 if mx == infinity or len(dist) < n else mx
