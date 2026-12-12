# Longest Word

class Solution:
    def longest(self, arr):
        # code here
        
        # return max(arr, key = len)
        
        max_val = arr[0]
        for ch in arr:
            if len(ch) > len(max_val):
                max_val = ch
        return max_val
        
