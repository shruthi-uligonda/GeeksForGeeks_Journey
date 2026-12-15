# Power of Four

class Solution:
    def isPowerOfFour(self, n):
        i = 1
        while i <= n:
            if i == n:
                return True
            i *= 4
        return False
