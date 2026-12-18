# dota2 senate
# https://neetcode.io/problems/dota2-senate/question
# code by aveia@github

class Solution:
    def predictPartyVictory(self, senate: str) -> str:

        class Senator:
            def __init__(self, type, prev, next):
                self.type, self.prev, self.next = type, prev, next
                self.rival = 'D' if type == 'R' else 'R'

        first, last = None, None
        qty = {'R': 0, 'D': 0}

        for s in senate:
            qty[s] += 1
            if last is None:
                last = Senator(s, None,  None)
                first = last
            else:
                new = Senator(s, last, first)
                last.next = new
                last = new
        first.prev = last

        cur = first
        while cur:
            if not qty[cur.rival]:
                return 'Radiant' if cur.type == 'R' else 'Dire'

            # remove next rival
            rival = cur.next
            while rival.type == cur.type:
                rival = rival.next
            rival.prev.next = rival.next
            rival.next.prev = rival.prev
            qty[rival.type] -= 1

            cur = cur.next
