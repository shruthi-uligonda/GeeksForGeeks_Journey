# Check Power of 3

class Solution:
    def isPowerOf3(self, n):
        # code here
        power = 1
        while power < n:
            power *= 3
        return power == n 
