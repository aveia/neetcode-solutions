# first missing positive
# https://neetcode.io/problems/first-missing-positive/question
# code by aveia@github

# TODO: improve it

class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n = len(nums)

        i, j = 0, 0
        for j in range(n):
            if 0 < nums[j] <= n:
                nums[i] = nums[j]
                i += 1
            else:
                n -= 1

        nums = nums[:n]

        offset = -1
        while nums and len(nums) + offset >= 0:
            i = len(nums) + offset
            x = nums[i]

            if x > len(nums):
                nums.pop()
                continue

            pos = x - 1
            if nums[pos] != x:
                nums[pos], nums[i] = nums[i], nums[pos]
            elif pos != i:
                nums.pop()
            else:
                offset -= 1

        for i in range(len(nums)):
            if i != nums[i] - 1:
                return i + 1

        return len(nums) + 1
