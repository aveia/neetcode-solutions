# majority element ii
# https://neetcode.io/problems/majority-element-ii/question
# code by aveia@github
# starred

class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        qty = {}
        for x in nums:
            if x in qty:
                qty[x] += 1
            elif len(qty) < 2:
                qty[x] = 1
            else:
                for k in list(qty):
                    qty[k] -= 1
                    if not qty[k]:
                        del qty[k]
        return [x for x in qty if nums.count(x) > len(nums) // 3]
