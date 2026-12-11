# Distinct Sum in Array of 1 to n

class Solution:
    def sumOfDistinct(self, arr):
        # code here
        set_arr = set(arr)
        return sum(set_arr)
