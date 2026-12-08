# Sum Array Puzzle

class Solution:
    def sumArray(self, arr):
        # code here
        total = sum(arr)
        for i in range(len(arr)):
            arr[i] = total - arr[i]
        return arr
