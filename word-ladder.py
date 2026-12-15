# word ladder
# https://neetcode.io/problems/word-ladder/question
# code by aveia@github

class Solution:
    def ladderLength(self, begin_word: str, end_word: str, word_list: list[str]) -> int:
        from collections import deque

        letters = [chr(ord('a') + i) for i in range(26)]
        words = set(word_list)
        queue = deque([(1, begin_word)])
        visited = set()

        while queue:
            d, word = queue.popleft()

            if word == end_word:
                return d

            visited.add(word)

            for i in range(len(word)):
                for l in letters:
                    new_word = word[:i] + l + word[i + 1:]
                    if new_word in words and word != new_word and new_word not in visited:
                        queue.append((d + 1, new_word))

        return 0
