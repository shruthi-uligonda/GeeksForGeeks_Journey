# Maximum Height of Staircase

class Solution:

    def maxHeight(self, n: int) -> int:
        """code here"""
        k = int((2 * n) ** 0.5)
        return k - 1 if k * (k + 1) // 2 > n else k
