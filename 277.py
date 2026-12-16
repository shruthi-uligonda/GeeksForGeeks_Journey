# Jumpy Ball

class Solution:
    def jumpyBall(self, h):
        # code here
        total_distance = 0
        while h > 0:
            total_distance += 2 * h
            h //= 2
        return total_distance
