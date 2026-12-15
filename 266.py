# Final Amount with Compound Interest

import math
class Solution:
    def calculateFutureValue(self, p, t, n, r):
        # code here
        annual_interest = p * ((1 + (r / (100 * n))) ** (n * t))
        return math.floor(annual_interest)
