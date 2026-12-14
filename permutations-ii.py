# permutations ii
# https://neetcode.io/problems/permutations-ii/question
# code by aveia@github

class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        from collections import defaultdict

        hist = defaultdict(int)
        for x in nums:
            hist[x] += 1

        perms = []

        def gen_perms(n, p):
            nonlocal perms

            if not n:
                perms.append(p)

            for x in hist:
                if not hist[x]:
                    continue

                hist[x] -= 1
                gen_perms(n - 1, p + [x])
                hist[x] += 1

        gen_perms(len(nums), [])

        return perms
