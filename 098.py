# Missing in Another Shuffled

class Solution:
    def findMissing(self, arr1,arr2):
        # code here
        return sum(arr1) - sum(arr2)
