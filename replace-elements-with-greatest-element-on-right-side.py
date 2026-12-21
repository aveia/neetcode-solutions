# replace elements with greatest element on right side
# https://neetcode.io/problems/replace-elements-with-greatest-element-on-right-side/question
# code by aveia@github

class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:

        mx = arr[-1]
        for i in range(len(arr) - 2, -1, -1):
            cur = arr[i]
            arr[i] = mx
            mx = max(arr[i], cur)
        arr[-1] = -1

        return arr
