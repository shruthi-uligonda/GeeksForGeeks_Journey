# Sum of Divisors

class Solution:
    def divSum (self, n):
        # code here 
        if n <= 1:
            return 0
        sum_of_div = 1
        i = 2
        while i * i <= n:
            if n % i == 0:
                sum_of_div += i
                paired = n // i
                if paired != i and paired != n:
                    sum_of_div += paired
            i += 1
        return sum_of_div
