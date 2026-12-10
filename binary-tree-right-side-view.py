# binary tree right side view
# https://neetcode.io/problems/binary-tree-right-side-view/question
# code by aveia@github

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # def rightSideView(self, root) -> list[int]:

    #     levels = []

    #     def traverse(node, level, idx):
    #         if not node:
    #             return

    #         nonlocal levels
    #         if level == len(levels):
    #             levels.append((node.val, idx))
    #         elif idx > levels[level][1]:
    #             levels[level] = (node.val, idx)

    #         traverse(node.left, level + 1, idx * 2 + 1)
    #         traverse(node.right, level + 1, idx * 2 + 2)

    #     traverse(root, 0, 0)

    #     return list(map(lambda x: x[0], levels))

    def rightSideView(self, root) -> list[int]:

        levels = []

        def traverse(node, level=0):
            if not node:
                return

            nonlocal levels
            if level < len(levels):
                levels[level] = node.val
            else:
                levels.append(node.val)

            traverse(node.left, level + 1)
            traverse(node.right, level + 1)

        traverse(root)

        return levels
