# n-queens
# https://neetcode.io/problems/n-queens/question
# code by aveia@github

class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:

        res = []
        queens = []

        def add_solution():
            board = [['.' for _ in range(n)] for _ in range(n)]
            for i, j in queens:
                board[i][j] = 'Q'
            for i in range(n):
                board[i] = ''.join(board[i])
            res.append(board)

        def safe(i, j):
            for a, b in queens:
                if b == j:
                    return False
                if a + b == i + j:
                    return False
                if a - b == i - j:
                    return False
            return True

        def backtrack(i):
            nonlocal queens

            if len(queens) == n:
                return add_solution()

            for j in range(n):
                if safe(i, j):
                    queens.append((i, j))
                    backtrack(i + 1)
                    queens.pop()

        backtrack(0)

        return res
