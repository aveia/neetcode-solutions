# house robber iii
# https://neetcode.io/problems/house-robber-iii/question
# code by aveia@github

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rob(self, root) -> int:

        def money(node):
            if node is None:
                return 0, 0, 0

            l, ll, lr = money(node.left)
            r, rl, rr = money(node.right)

            return max(node.val + ll + lr + rl + rr, l + r), l, r

        return money(root)[0]
