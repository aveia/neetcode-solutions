# boats to save people
# https://neetcode.io/problems/boats-to-save-people/question
# code by aveia@github

# TODO: explain it

class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort(reverse=True)

        boats = 0
        i, j = 0, len(people) - 1
        remaining = len(people)

        while remaining:
            max_companion_weight = limit - people[i]
            if not max_companion_weight:
                i += 1
                remaining -= 1
            elif j > i and people[i] + people[j] <= limit:
                i += 1
                j -= 1
                remaining -= 2
            else:
                i += 1
                remaining -= 1
            boats += 1

        return boats
