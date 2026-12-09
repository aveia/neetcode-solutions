# longest repeating character replacement
# https://neetcode.io/problems/longest-repeating-substring-with-replacement/question
# code by aveia@github
# starred

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mx = 0
        charset = set(s)

        for char in charset:
            i, j = 0, 0
            qty = 0
            ar = k # available replacements

            while j < len(s):
                if ar or s[j] == char:
                    ar -= (s[j] != char)
                    qty += 1
                    j += 1
                else:
                    ar += (s[i] != char)
                    qty -= 1
                    i += 1
                mx = max(mx, qty)

        return mx
