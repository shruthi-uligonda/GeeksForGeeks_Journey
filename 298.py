# Middle of Stack

class Solution:
    def stackMiddle(self, stack):
        # code here
        n = (len(stack) - 1) // 2
        return stack[n]
