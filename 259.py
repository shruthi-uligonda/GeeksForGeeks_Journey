# Sum of product of x and y with floor(n/x) = y

class Solution:
    def sumofproduct(self, n: int) -> int:
        # code here
        sum_of_product = 0
        for x in range(1, n + 1):
            y = (n // x)
            sum_of_product += (x * y)
        return sum_of_product
