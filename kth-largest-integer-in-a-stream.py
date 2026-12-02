# kth largest element in a stream
# https://neetcode.io/problems/kth-largest-integer-in-a-stream/question
# code by aveia@github

import heapq as hq

class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.nums = nums

        hq.heapify(nums)
        while len(nums) > k:
            hq.heappop(nums)

    def add(self, val: int) -> int:
        hq.heappush(self.nums, val)

        if len(self.nums) > self.k:
            hq.heappop(self.nums)

        return self.nums[0]
