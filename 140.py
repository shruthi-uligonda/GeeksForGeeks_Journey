# Longest Increasing Subarray

class Solution:
    def longIncSubArr(self, arr):
        # code here
        left = best_left = 0
        right = length = 1
        while right < len(arr):
            if arr[right] > arr[right - 1]:
                if right - left + 1 > length:
                    length = right - left + 1
                    best_left = left
            else:
                left = right 
            right += 1
        return arr[best_left : best_left + length]
