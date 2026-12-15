# delete leaves with a given value
# https://neetcode.io/problems/delete-leaves-with-a-given-value/question
# code by aveia@github

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def removeLeafNodes(self, root, target: int):

        def remove(node):
            if not node:
                return None

            node.left = remove(node.left)
            node.right = remove(node.right)

            if not (node.left or node.right) and target == node.val:
                return None

            return node

        return remove(root)
