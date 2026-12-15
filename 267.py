# Sum of fifth powers of the first n natural numbers

class Solution:
    def sumOfFifthPowers(self, n: int) -> int:
        # code here
        sum_value = 0
        for i in range(n + 1):
            sum_value += i ** 5
        return sum_value
