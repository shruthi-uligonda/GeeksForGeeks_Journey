# Square Divisors

class Solution:
    def squareFactor(self, n):
        # code here
        count = 0
        i = 1
        while i * i <= n:
            sq = i * i
            if n % sq == 0:
                count += 1
            i += 1
        return count    
