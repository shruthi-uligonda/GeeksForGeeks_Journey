# 1-D Prefix Sum

class Solution:
    def prefSum(self, arr):
        # code here
        result = []
        sum_val = 0
        for num in arr:
            sum_val += num
            result.append(sum_val)
        return result
