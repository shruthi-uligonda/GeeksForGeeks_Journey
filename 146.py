# Bird and Max Fruit Gathering

class Solution:

    def maxFruits(self, arr: list[int], m: int) -> int:
        """ code here """
        n = len(arr)
        max_val = curr_sum = 0
        left = right = 0
        while right < n + m - 1:
            curr_sum += arr[right % n]
            if right - left + 1 == m:
                max_val = max(max_val, curr_sum)
                curr_sum -= arr[left % n]
                left += 1
            right += 1
        return max_val
