# majority element
# https://neetcode.io/problems/majority-element/question
# code by aveia@github

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        k, qty = 0, 0
        for x in nums:
            if x == k:
                qty += 1
            elif not qty:
                k = x
            else:
                qty -= 1
        return k
