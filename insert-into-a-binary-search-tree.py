# insert into a binary search tree
# https://neetcode.io/problems/insert-into-a-binary-search-tree/question
# code by aveia@github

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def insertIntoBST(self, root, val: int):

        def insert(node):
            if node is None:
                return TreeNode(val)
            elif val < node.val:
                node.left = insert(node.left)
            else:
                node.right = insert(node.right)
            return node

        return insert(root)
