# Quadratic Equation Roots

import math
class Solution:
    def quadraticRoots(self, a, b, c):
        # code here
        d = b * b - 4 * a * c
        if d < 0:
            return [-1]
        sqrt_d = math.sqrt(d)
        r1 = math.floor((-b + sqrt_d) / (2 * a))
        r2 = math.floor((-b - sqrt_d) / (2 * a))
        return sorted([r1, r2], reverse = True)
