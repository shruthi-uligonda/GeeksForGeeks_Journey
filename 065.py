# Reverse Array in Groups

class Solution:

    def reverseInGroups(self, arr, k):
        """code here"""
        n = len(arr)
        for i in range(0, n, k):
            arr[i:i+k] = arr[i:i+k][::-1]  
            ''' First Reverse the half portion with [0:3] and then
            i becomes 3. In next iteration the reverse will be
            from [3:6]'''
        return arr
