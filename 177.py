# Red OR Green

class Solution:
    def redOrGreen(self, s: str) -> int:
        # code here
        R_count = 0
        G_count = 0
        for ch in s:
            if ch == "R":
                R_count += 1
            else:
                G_count += 1
        return min(R_count, G_count)
