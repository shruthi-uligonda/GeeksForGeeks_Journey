# Minimum Element Meeting

class Solution:
    def minimumInteger(self, arr: list[int]) -> int:
        """ code here """
        n = len(arr)
        s = sum(arr)
        for x in sorted(arr):
            if (s <= n * x):
                return x
        return -1
