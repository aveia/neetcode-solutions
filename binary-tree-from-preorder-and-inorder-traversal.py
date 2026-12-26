# construct binary tree from preorder and inorder traversal
# https://neetcode.io/problems/binary-tree-from-preorder-and-inorder-traversal/question
# code by aveia@github

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]):
        n = len(preorder)

        idx = {}
        for i, x in enumerate(inorder):
            idx[x] = i

        def build(pre_0, pre_n, in_0, in_n):
            if pre_n - pre_0 <= 0 or in_n - in_0 <= 0:
                return None

            root = preorder[pre_0]
            root_offset = idx[root] - in_0

            return TreeNode(
                root,
                build(pre_0 + 1, pre_0 + 1 + root_offset, in_0, in_0 + root_offset),
                build(pre_0 + 1 + root_offset, pre_n, in_0 + root_offset + 1, in_n)
            )

        return build(0, n, 0, n)
