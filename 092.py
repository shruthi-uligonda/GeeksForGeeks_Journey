# last Duplicate in Sorted

class Solution:
    def dupLastIndex(self, arr):
        # Complete the function
        last_idx = -1
        last_val = -1
        for i in range(len(arr) - 1):
            if arr[i] == arr[i + 1]:
                last_idx = i + 1
                last_val = arr[i]
        return [last_idx, last_val]
        
                
