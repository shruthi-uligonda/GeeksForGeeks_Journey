# Nth Even Fibonacci

class Solution:
    def nthEvenFibonacci (self, n):
        # code here 
        a, b = 0, 1
        while 1:
            a, b = b, a + b
            if b % 2 == 0:
                n -= 1
                if n == 0:
                    return b
