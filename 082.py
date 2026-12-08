# Multiply Left and Right Array

class Solution:
    def multiply(self, arr):
        # Code here
        mid = len(arr) // 2
        left_sum = sum(arr[:mid])
        right_sum = sum(arr[mid:])
        return left_sum * right_sum
