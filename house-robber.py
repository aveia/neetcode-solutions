# house robber
# https://neetcode.io/problems/house-robber/question
# code by aveia@github

# TODO: improve it if possible

class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        max_including = [0] * n
        max_including[0] = nums[0]
        max_including[1] = nums[1]

        max_excluding = [0] * n
        max_excluding[1] = nums[0]

        for i in range(2, n):
            max_including[i] = nums[i] + max(max_including[i - 2], max_excluding[i - 1])
            max_excluding[i] = max(max_including[i - 1], max_excluding[i - 1])

        return max(
            max_including[n - 1],
            max_excluding[n - 1],
        )
