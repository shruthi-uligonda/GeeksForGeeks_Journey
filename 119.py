# Product of Array

class Solution:
    def product(self, arr: list[int]) -> int:
        # code here
        k = 1000000007
        product = 1
        for i in range(len(arr)):
            product *= arr[i]
        if product < k:
            return product
        else:
            return (product % k)
