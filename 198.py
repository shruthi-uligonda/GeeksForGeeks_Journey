# Good String

class Solution:
    def isGoodString(self, s: str) -> bool:
        # code here.
        for i in range(len(s) - 1):
            diff = abs(ord(s[i]) - ord(s[i + 1]))
            cyclic_dist = min(diff, 26 - diff)
            if cyclic_dist != 1:
                return False
        return True
