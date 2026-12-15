# Calculate nPr

class Solution:
    def nPr(self, n: int, r: int) -> int:
        # code here
        fact1 = 1
        fact2 = 1
        for i in range(1, n + 1):
            fact1 *= i
        for j in range(1, (n - r) + 1):
            fact2 *= j
        return fact1 // (fact2)
