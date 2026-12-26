# stone game ii
# https://neetcode.io/problems/stone-game-ii/question
# code by aveia@github
# starred

class Solution:
    def stoneGameII(self, piles: list[int]) -> int:
        n = len(piles)
        alice = False

        memo = {}

        def stone_game(who, m, i):
            if i >= n:
                memo[(who, m, i)] = (0, 0)
                return memo[(who, m, i)]

            if (who, m, i) in memo:
                return memo[(who, m, i)]

            best_score = None
            stones = 0
            for x in range(1, 1 + min(n - i, 2 * m)):
                stones += piles[i + x - 1]

                round_score = (stones, 0) if who is alice else (0, stones)
                recursive_score = stone_game(not who, max(m, x), i + x)
                score = (round_score[0] + recursive_score[0], round_score[1] + recursive_score[1])

                if best_score is None or score[who] - score[not who] > best_score[who] - best_score[not who]:
                    best_score = score

            memo[(who, m, i)] = best_score
            return best_score

        alice_max_stones = stone_game(alice, 1, 0)[0]
        return alice_max_stones
