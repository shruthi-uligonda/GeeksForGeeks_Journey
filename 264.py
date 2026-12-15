# 12-hour Clock Addition

class Solution:
    def clockSum(self, x, y):
        # code here
        return ((x + y - 1) % 12) + 1
