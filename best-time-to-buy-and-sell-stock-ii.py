# best time to buy and sell stock ii
# https://neetcode.io/problems/best-time-to-buy-and-sell-stock-ii/question
# code by aveia@github

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        return sum(max(0, prices[i] - prices[i - 1]) for i in range(1, len(prices)))
