# Position with Repeated Even Selection

class Solution:
    def nthPosition(self, n: int) -> int:
        # code here
        power_of_two =1
        while power_of_two * 2 <= n:
            power_of_two *= 2
        return power_of_two
