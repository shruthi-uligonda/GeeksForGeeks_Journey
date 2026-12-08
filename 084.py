# Balanced Array

class Solution:
    def minValueToBalance(self, arr: list[int]) -> int:
        # code here
        mid = len(arr) // 2
        left_sum = sum(arr[:mid])
        right_sum = sum(arr[mid:])
        add = abs(left_sum - right_sum)
        return add
