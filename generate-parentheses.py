# generate parentheses
# https://neetcode.io/problems/generate-parentheses/question
# code by aveia@github

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []

        def gen(o, c, s):
            # o: number of parentheses to open
            # c: number of parentheses to close
            # s: the string up until this funcall
            if not o:
                return res.append(s + c * ')')
            gen(o - 1, c + 1, s + '(')
            if c:
                gen(o, c - 1, s + ')')

        gen(n, 0, '')

        return res
