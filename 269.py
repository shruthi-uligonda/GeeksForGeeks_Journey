# Sum of Multiples of 3 or 7

class Solution:
    def sum(self, n):
        # code here
        sum_of_multiple = 0
        for i in range(1, n):
            if i % 3 == 0 or i % 7 == 0:
                sum_of_multiple += i
        return sum_of_multiple
