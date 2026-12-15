# GCD of Array

import math

class Solution:
    def gcd(self, arr: list[int]) -> int:
        # code here
        gcd = arr[0]
        for i in range(1, len(arr)):
            gcd = math.gcd(gcd, arr[i])
            if gcd == 1:
                return 1
        return gcd
