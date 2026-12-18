# design circular queue
# https://neetcode.io/problems/design-circular-queue/question
# code by aveia@github

class MyCircularQueue:

    def __init__(self, k: int):
        self.q = [0] * k
        self.k = k
        self.i = 0
        self.n = 0

    def enQueue(self, value: int) -> bool:
        if self.n == self.k:
            return False
        self.q[(self.i + self.n) % self.k] = value
        self.n += 1
        return True

    def deQueue(self) -> bool:
        if not self.n:
            return False
        self.i = (self.i + 1) % self.k
        self.n -= 1
        return True

    def Front(self) -> int:
        return -1 if self.isEmpty() else self.q[self.i]

    def Rear(self) -> int:
        return -1 if self.isEmpty() else self.q[(self.i + self.n - 1) % self.k]

    def isEmpty(self) -> bool:
        return not self.n

    def isFull(self) -> bool:
        return self.n == self.k
