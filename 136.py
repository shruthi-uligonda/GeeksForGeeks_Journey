# Check Distinct Array

class Solution:
    def isDistinct(self, arr):
        # code here
        s = set(arr)
        if len(arr) != len(s):
            return False
        return True
