# First and Second Smallest

class Solution:
    def minAnd2ndMin(self, arr):
        # code here
        min_val = second_min = float('inf')
        if len(arr) <= 1:
            return [-1]
        for i in range(0, len(arr)):
            if arr[i] < min_val:
                second_min = min_val
                min_val = arr[i]
            elif arr[i] > min_val and arr[i] < second_min:
                second_min = arr[i]
        if second_min == float('inf'):
            return [-1]
        return [min_val, second_min]
