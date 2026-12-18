# Maximum Height Tree

class Solution:
    def height(self, n):
        # code here
        h = 0
        while (h + 1) * (h + 2) // 2 <= n:
            h += 1
        return h
