# Strongest Neighbour 

class Solution:
    def maxAdj(self, arr):
        # code here
        for i in range(0, len(arr) - 1):
            if arr[i] < arr[i + 1]:
                arr[i] = arr[i + 1]
        arr.pop()
        return arr
