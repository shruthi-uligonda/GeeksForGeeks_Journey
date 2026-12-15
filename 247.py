# Check Perfect Square

class Solution:
    def isPerfectSquare(self, n: int) -> bool:
        # code here
        i = 1
        while i * i <= n:
            if i * i == n:
                return True
            i += 1
        return False
