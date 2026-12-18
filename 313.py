# First and Last in Sorted

class Solution:
    def find(self, arr, x):
        # code here
        if x not in arr:
            return [-1, -1]
        first_occ = arr.index(x)
        last_occ = len(arr) - 1 - arr[::-1].index(x)
        return [first_occ, last_occ]
