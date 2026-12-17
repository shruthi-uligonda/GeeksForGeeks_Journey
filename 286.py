# Parenthesis Checker

class Solution:
    def isBalanced(self, s):
        # code here
        
        stack = []
        pairs = { ')':'(', '}':'{', ']':'['}
        
        for ch in s:
            if ch in pairs.values():
                stack.append(ch)
            elif ch in pairs:
                if not stack or stack[-1] != pairs[ch]:
                    return False
                stack.pop()
        return len(stack) == 0
