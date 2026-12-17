# Delete Smaller Than Next

class Solution:
    def deleteElement(self, arr, k):
        # code here
        stack = []
        
        for x in arr:
            while stack and k > 0 and stack[-1] < x:
                stack.pop()
                k -= 1
            stack.append(x)
        return stack
