# Middle of Three

class Solution:
    def middle(self, a, b, c):
        #code here
        max_val = max(a,b,c)
        min_val = min(a,b,c)
        return (a + b + c) - (max_val + min_val)
