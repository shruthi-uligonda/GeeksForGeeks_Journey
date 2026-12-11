# Minimum Product Pair

class Solution:
    def printMinimumProduct(self, arr):
        # code here
        min_val = float('inf')
        second_min = float('inf')
        for num in arr:
            if num <= min_val:
                second_min = min_val
                min_val = num
            elif num < second_min:
                second_min = num
        return (min_val * second_min)
