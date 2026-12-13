# Maximum Integer Value

class Solution:
    def maximumIntegerValue(self, s: str) -> int:
        # code here
        res = int(s[0])
        for ch in s[1:]:
            d = int(ch)
            if res <= 1 or d <= 1:
                res += d
            else:
                res *= d
        return res
