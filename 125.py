# Closest in Sorted Array

class Solution:
    def findClosest(self, arr, k):
        # code here
        result = []
        value = 0
        for i in range(len(arr)):
            value = abs(arr[i] - k)
            result.append(value)
            
        closet_value = result[0]
        closet_index = 0
        for j in range(len(result)):
            if closet_value >= result[j]:
                closet_value = result[j]
                closet_index = j
        return arr[closet_index]
