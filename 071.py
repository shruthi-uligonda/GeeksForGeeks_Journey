# Count Smaller in Array

class Solution:
    def countOfElements(self, x, arr):
        # code here
        count = 0
        for i in range(len(arr)):
            if arr[i] <= x:
                count += 1
        return count 
