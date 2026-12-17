# Reverse Array Using Stack

class Solution:
    def reverseArray(self, arr):
        # code here
        stack = []
        for num in arr:
            stack.append(num)
        idx = 0
        while stack:
            arr[idx] = stack.pop()
            idx += 1
        return arr
