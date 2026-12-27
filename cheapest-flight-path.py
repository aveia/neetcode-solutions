# cheapest flights within k stops
# https://neetcode.io/problems/cheapest-flight-path/question
# code by aveia@github

class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        from collections import defaultdict
        from heapq import heappush, heappop

        adj_list = defaultdict(list)
        for a, b, price in flights:
            adj_list[a].append((price, b))

        k += 1 # include destination
        heap = [(0, 0, src)]
        visited = set()

        while heap:
            price, stops, airport = heappop(heap)

            if stops > k or (airport, stops) in visited:
                continue

            if airport == dst:
                return price

            visited.add((airport, stops))

            for leg_price, next_airport in adj_list[airport]:
                heappush(heap, (price + leg_price, stops + 1, next_airport))

        return -1
