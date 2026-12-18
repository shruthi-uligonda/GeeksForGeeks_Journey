# Rotate Array

class Solution:
    def rotateArr(self, arr, d):
        # code here
        n = len(arr)
        d = d % n
        arr[:d] = arr[:d][::-1]
        arr[d:] = arr[d:][::-1]
        arr[:] = arr[::-1]
        
