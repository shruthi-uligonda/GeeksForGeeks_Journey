# Mean or Average of Array

class Solution:
    def findMean(self, arr):
        # code here 
        sum_val = sum(arr)
        mean = sum_val // len(arr)
        return mean
