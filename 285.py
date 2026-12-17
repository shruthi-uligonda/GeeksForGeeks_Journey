# Array to Stack

class Solution:
    
    #  Push elements of an array into a stack.
    def push(self, arr):
        stack = []
        if not arr:
            return stack 
        for i in range(len(arr)):
            stack.append(arr[i])
        return stack
        
    #  Print elements of a stack and pop them.
    def printAndPop(self, stack):
        if not stack:
            return
        while stack:
            print(stack.pop(), end = " ")
