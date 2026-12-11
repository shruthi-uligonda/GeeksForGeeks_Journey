# Left Out Candies

class Solution:
    def leftCandies(self, n, m):
        # code here
        round_sum = n * (n + 1) // 2
        m %= round_sum
        for i in range(1, n + 1):
            if m >= i:
                m -= i
            else:
                break
        return m
