# Remove Two Consecutive Same

class Solution:
    def removeConsecutiveSame(self, arr):
        # code here
        stack = []
        
        for i in range(len(arr)):
            if stack and arr[i] == stack[-1]:
                stack.pop()
            else:
                stack.append(arr[i])
        return len(stack)
