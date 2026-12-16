# Make Distinct Sorted with Minimum Sum Increments

class Solution:
    def minSum(self, arr):
        # code here
        total_sum = arr[0]
        prev = arr[0]
        for i in range(1, len(arr)):
            if arr[i] <= prev:
                prev = prev + 1
            else:
                prev = arr[i]
            total_sum += prev 
        return total_sum
