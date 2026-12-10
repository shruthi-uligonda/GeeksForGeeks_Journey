# Maximum Average Subarray

class Solution:
    def findMaxAverage(self, arr, k):
        # code here
        left = right = sum_val = 0
        max_val = float('-inf')
        ans_idx = 0
        while right < len(arr):
            sum_val += arr[right]
            if right - left + 1 == k:
                if sum_val / k > max_val:
                    max_val = sum_val / k
                    ans_idx = left
                sum_val -=arr[left]
                left += 1
            right += 1
        return ans_idx
