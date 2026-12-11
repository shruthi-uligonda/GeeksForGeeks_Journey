# Reading Books

class Solution:
    def maxPoint(self, k, arr1, arr2):
        #code here
        max_val = 0
        for i in range(len(arr1)):
            times = int(k / arr1[i])
            if times * arr2[i] > max_val:
                max_val = times * arr2[i]
        return max_val
