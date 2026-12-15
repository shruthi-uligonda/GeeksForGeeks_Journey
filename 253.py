# Check For Fibonacci

class Solution:
    def isFibonacci(self, n):
        # code here
        if n == 0 or n == 1:
            return True
        start = 0
        second_start = 1
        while second_start <= n:
            if second_start == n:
                return True
            start, second_start = second_start, start + second_start
            
        return False
