# House Robber

class Solution:
    def maximizeMoney(self, n: int, k: int) -> int:
        # code here
        money = 0
        for i in range(0, n, 2):
            money += k
        return money
