# Get Smaller In Array

class Solution:
    def getSmaller(self, arr, target):
        # code here
        result = []
        for i in range(len(arr)):
            if arr[i] < target:
                result.append(arr[i])
        return result
