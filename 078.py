# Smaller and Larger in Sorted

class Solution:
    def getMoreAndLess(self, arr, target):
        # code here
        small_count = big_count = 0
        result = []
        for i in range(len(arr)):
            if arr[i] <= target:
                small_count += 1
            if arr[i] >= target:
                big_count += 1
        result.append(small_count)
        result.append(big_count)
        return result
