# Carol Number

class Solution:
    def nthCarol(self, n):
        # code here
        m = (1 << n) - 1
        return m * m - 2
