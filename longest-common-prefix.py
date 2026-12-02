# longest common prefix
# https://neetcode.io/problems/longest-common-prefix/question
# code by aveia@github

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix = ''
        min_len = min(map(len, strs))
        for i in range(min_len):
            eq = all(map(lambda s: s[i] == strs[0][i], strs))
            if eq:
                prefix += strs[0][i]
            else:
                break
        return prefix
