# Sum of n Even Squares

class Solution:
    def sumSqEven(self, n: int) -> int:
        # code here
        even = 2
        total = 0
        for _ in range(n):
            total += even ** 2
            even += 2
        return total
