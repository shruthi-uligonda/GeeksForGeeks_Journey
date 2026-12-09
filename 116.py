# Floor and Ceil in Unsorted 

class Solution:
    def getFloorAndCeil(self, x: int, arr: list) -> list:
        # code here
        min_val = max_val = -1
        for i in range(len(arr)):
            if arr[i] <= x and arr[i] > min_val:
                min_val = arr[i]
            if arr[i] >= x and (max_val == -1 or arr[i] < max_val):
                max_val = arr[i]
        return [min_val, max_val]
