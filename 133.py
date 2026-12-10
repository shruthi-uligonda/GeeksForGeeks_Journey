# Maximum Pairwise Computed Value

""" Structure of Height
class Height:

    def __init__(self, feet, inches):
        self.feet = feet
        self.inches = inches

"""
class Solution:
    def findMax(self,arr):
        # code here
        max_height = 0
        for item in arr:
            total_inches = item.feet * 12 + item.inches
            if total_inches > max_height:
                max_height = total_inches
        return max_height
