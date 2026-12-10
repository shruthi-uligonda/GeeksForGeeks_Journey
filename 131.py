# Max Same Consecutive

class Solution:
    def maxConsecBits(self, arr):
        #code here 
        max_count = right = 1
        left = 0
        while right < len(arr):
            if arr[left] == arr[right]:
                max_count = max(max_count, right - left + 1)
            else:
                left = right
            right += 1
        return max_count
