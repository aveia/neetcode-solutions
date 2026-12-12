# house robber ii
# https://neetcode.io/problems/house-robber-ii/question
# code by aveia@github
# starred

class Solution:

    # def rob(self, nums: list[int]) -> int:
    #     n = len(nums)
    #     if n == 1:
    #         return nums[0]

    #     max_from_0 = [0] * (n - 1)
    #     max_from_0[0] = nums[0]
    #     max_from_1 = [0] * (n - 1)

    #     for i in range(1, n - 1):
    #         max_from_0[i] = max(nums[i] + max_from_0[i - 2], max_from_0[i - 1])
    #         max_from_1[i] = max(nums[i] + (max_from_1[i - 2] if i >= 2 else 0), max_from_1[i - 1])

    #     return max(max_from_0[n - 2], nums[n - 1] + (max_from_1[n - 3] if n >= 3 else 0))

    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        max_from_0 = [nums[0], max(nums[0], nums[1])]
        max_from_1 = [0, nums[1]]

        for i in range(2, n):
            max_from_0.append(max(nums[i] + max_from_0[i - 2], max_from_0[i - 1]))
            max_from_1.append(max(nums[i] + max_from_1[i - 2], max_from_1[i - 1]))

        return max(max_from_0[n - 2], max_from_1[n - 1])
