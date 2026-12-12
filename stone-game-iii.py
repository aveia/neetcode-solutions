# stone game iii
# https://neetcode.io/problems/stone-game-iii/question
# code by aveia@github

class Solution:
    def stoneGameIII(self, stones: list[int]) -> str:
        n = len(stones)
        stones.reverse()
        memo = {}

        def play(r, alice=True):
            sign = 1 if alice else -1
            if r <= 1:
                memo[(r, alice)] = sign * sum(stones[:r])
                return memo[(r, alice)]

            if (r, alice) in memo:
                return memo[(r, alice)]

            fn = max if alice else min
            memo[(r, alice)] = fn(sign * sum(stones[r-k:r]) + play(r - k, not alice) for k in [1,2,3])
            return memo[(r, alice)]

        score = play(n)

        return 'Alice' if score > 0 else 'Bob' if score < 0 else 'Tie'
