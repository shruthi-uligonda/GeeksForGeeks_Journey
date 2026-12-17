# Reverse Using Stack

class Solution:
    def reverse(self, s: str) -> str:
        #code here 
        stack = []
        for ch in s:
            stack.append(ch)
        idx = 0
        new_string = ""
        while stack:
            new_string += stack.pop()
            idx += 1
        return new_string
