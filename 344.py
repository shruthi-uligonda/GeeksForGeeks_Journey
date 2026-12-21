# Smallest Root of Digit Sum Equation

class Solution:
    def root(self, n: int) -> int:
        # code here
        def digit_sum(x: int) -> int:
            return sum(int(d) for d in str(x))
            
        start = max(1, int(n ** 0.5) - 100)
        end = int(n ** 0.5)
        
        for x in range(start, end + 1):
            if x * x + digit_sum(x) * x == n:
                return x
        return -1
