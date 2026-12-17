# partition to k equal sum subsets
# https://neetcode.io/problems/partition-to-k-equal-sum-subsets/question
# code by aveia@github
# starred

class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:

        n, s = len(nums), sum(nums)
        if sum(nums) % k:
            return False

        target = s // k
        if max(nums) > target:
            return False

        stack = [(0, target)]
        seen = set()
        all_used = 2 ** n - 1

        while stack:
            bitmask, gap = stack.pop()

            if bitmask == all_used:
                return gap == target

            for i, x in enumerate(nums):
                if bitmask & 2 ** i or x > gap:
                    continue

                new_bitmap = bitmask | 2 ** i
                if new_bitmap in seen:
                    continue

                new_gap = gap - x or target

                stack.append((new_bitmap, new_gap))
                seen.add(new_bitmap)

        return False
