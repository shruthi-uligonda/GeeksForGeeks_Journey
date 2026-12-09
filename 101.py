# Min Decrement by k Operations to Limit Array

class Solution:
    def minOps(self, arr, k):
        # code here
        count = 0
        for num in arr:
            if num > k:
                count += (num - 1) // k
        return count
