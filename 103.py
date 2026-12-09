# Two Max Adjacent in an Array

class Solution:
    def maxAdjSum(self, arr):
        # code here
        adj_sum = 0
        for i in range(0, len(arr) - 1):
            sum_val = arr[i] + arr[i + 1]
            adj_sum = max(adj_sum, sum_val)
        return adj_sum
