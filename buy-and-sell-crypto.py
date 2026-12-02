# best time to buy and sell stock
# https://neetcode.io/problems/buy-and-sell-crypto/question
# code by aveia@github

class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        deltas = []
        for i in range(1, len(prices)):
            deltas.append(prices[i] - prices[i - 1])

        m = 0
        cur = 0
        for d in deltas:
            cur += d
            if cur < 0:
                cur = 0
            m = max(m, cur)
        return m
