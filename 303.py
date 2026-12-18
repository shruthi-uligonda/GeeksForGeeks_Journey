# Target with Repeated 1, 2 and 3 Jumps

class Solution:
    def jumpingGeek(self, n):
        # code here
        rem = n % 6
        return rem in (0,1,3)
            
