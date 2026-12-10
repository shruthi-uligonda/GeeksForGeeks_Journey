# Majority in Sorted Array

class Solution:
    def isMajority(self, arr):
        # code here
        n = len(arr)
        mid = n // 2
        count = 0
        mid_element = arr[mid]
        for i in range(n):
            if arr[i] == mid_element:
                count += 1
        return count > mid
