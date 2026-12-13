# Check if divisible by 11

class Solution:
    def divisibleBy11(self, s: str) -> bool:
        # code here
        sum_val1 = 0
        sum_val2 = 0
        for i in range(0, len(s), 2):
            sum_val1 += int(s[i])
        for i in range(1, len(s), 2):
            sum_val2 += int(s[i])
        return abs(sum_val1 - sum_val2) % 11 == 0
