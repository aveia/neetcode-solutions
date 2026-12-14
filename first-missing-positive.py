# first missing positive
# https://neetcode.io/problems/first-missing-positive/question
# code by aveia@github
# starred

class Solution:

    # def firstMissingPositive(self, nums: list[int]) -> int:
    #     i, j, n = 0, 0, len(nums)
    #     for j in range(n):
    #         if 0 < nums[j] <= n:
    #             nums[i] = nums[j]
    #             i += 1
    #         else:
    #             n -= 1

    #     offset = -1
    #     while (i := n + offset) >= 0:
    #         pos = nums[i] - 1
    #         if pos >= n: # outside range
    #             n -= 1
    #         elif nums[i] != nums[pos]:
    #             nums[i], nums[pos] = nums[pos], nums[i]
    #         elif pos != i: # found duplicate
    #             n -= 1
    #         else:
    #             offset -= 1

    #     for i in range(n):
    #         if nums[i] != i + 1:
    #             return i + 1

    #     return n + 1

    def firstMissingPositive(self, nums: list[int]) -> int:
        for i in range(len(nums)):
            while nums[i] != i + 1 and 0 < nums[i] <= len(nums) and nums[i] != nums[nums[i] - 1]:
                j = nums[i] - 1
                nums[i], nums[j] = nums[j], nums[i]

        for i in range(len(nums)):
            if nums[i] != i + 1:
                return i + 1

        return len(nums) + 1
