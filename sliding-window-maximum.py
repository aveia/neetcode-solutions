# sliding window maximum
# https://neetcode.io/problems/sliding-window-maximum/question
# code by aveia@github

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        import heapq as hq
        from collections import defaultdict

        res = []
        window = []
        count = defaultdict(int)

        for i in range(k):
            hq.heappush_max(window, nums[i])
            count[nums[i]] += 1
        res.append(window[0])

        for i in range(len(nums) - k):
            to_remove = nums[i]
            to_add = nums[i + k]

            count[to_remove] -= 1
            if not count[to_remove]:
                del count[to_remove]

            hq.heappush_max(window, to_add)
            count[to_add] += 1

            while window and not count[window[0]]:
                hq.heappop_max(window)

            res.append(window[0])

        return res
