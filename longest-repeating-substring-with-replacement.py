# longest repeating character replacement
# https://neetcode.io/problems/longest-repeating-substring-with-replacement/question
# code by aveia@github

# TODO: improve it

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        mx = 0
        charset = set(s)

        for char in charset:
            i, j = 0, -1
            qty = 0
            ar = k # available replacements

            while j + 1 < len(s):
                if s[j + 1] == char:
                    j += 1
                    qty += 1
                elif ar:
                    j += 1
                    qty += 1
                    ar -= 1
                elif i > j:
                    i += 1
                    j += 1
                else:
                    i += 1
                    qty -= 1
                    ar = ar + (s[i - 1] != char)
                mx = max(mx, qty)

        return mx
