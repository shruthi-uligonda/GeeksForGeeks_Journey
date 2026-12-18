# Next Greater Element

class Solution:
    def nextLargerElement(self, arr):
        # code here
        n = len(arr)
        res = [-1] * n
        stack = []
        
        for i in range(n):
            while stack and arr[i] > arr[stack[-1]]:
                idx = stack.pop()
                res[idx] = arr[i]
            stack.append(i)
        return res
