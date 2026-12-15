# Divisible by M in a Range

class Solution:
    def countDivisibles(self, a, b, m):
        # Code Here
        '''count = 0
        for i in range(a, b + 1):
            if i % m == 0:
                count += 1
        return count 
'''
        return (b // m) - ((a - 1) // m)
