# Outermost Parentheses of Primitives

class Solution:
    def removeOuter(self, s):
        # code here
        stack = []
        l = []
        for ch in s:
            if ch =="(":
                if len(stack) > 0:
                    l.append(ch)
                stack.append(ch)
            else:
                stack.pop()
                if len(stack) > 0:
                    l.append(ch)
        return "".join(l)
