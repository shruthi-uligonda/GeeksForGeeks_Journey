# Check if divisible by 36

class Solution:
    def checkDivisibleBy36(self, s):
        # code here
        if len(s) == 1:
            return int(s) == 0
        if int(s[-2:]) % 4 != 0:
            return False
        else:
            return sum(int(d) for d in s) % 9 == 0
