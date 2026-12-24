# binary tree maximum path sum
# https://neetcode.io/problems/binary-tree-maximum-path-sum/question
# code by aveia@github

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root) -> int:

        def max_path(node):
            if node is None:
                return None, None

            left_subtree, left_terminal = max_path(node.left)
            right_subtree, right_terminal = max_path(node.right)

            max_subtree = (node.val
                + max(0, left_terminal if left_terminal is not None else 0)
                + max(0, right_terminal if right_terminal is not None else 0)
            )
            max_subtree = max(max_subtree, left_subtree) if left_subtree is not None else max_subtree
            max_subtree = max(max_subtree, right_subtree) if right_subtree is not None else max_subtree

            max_terminal = max(
                node.val + max(0, left_terminal if left_terminal is not None else 0),
                node.val + max(0, right_terminal if right_terminal is not None else 0)
            )
            return max_subtree, max_terminal

        return max_path(root)[0]
