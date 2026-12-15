# Sum of Odd Squares

class Solution:
    def sumofodd(self, n: int) -> int:
        # code here
        odd = 1
        total = 0
        for _ in range(n):
            total += odd ** 2
            odd += 2
        return total
