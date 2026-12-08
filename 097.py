# Max Triplet Sum

class Solution:
    def maxTripletSum(self, arr): 
        # Code Here
        sort_array = sorted(arr)
        return sum(sort_array[-3:])
