# Minimum Petrol for All Sub-Tracks

class Solution:
    def required(self, arr, k):
        # code here
        max_val = max(arr)
        if max_val <= k:
            return -1
        return max_val - k
