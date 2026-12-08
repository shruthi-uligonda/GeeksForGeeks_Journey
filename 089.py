# Sum of Distinct in an Array

class Solution:
    def findSum(self, arr):
        # code here
       s = set(arr)
       sum_val = sum(s)
       return sum_val
