# Cricket Average

import math

class Solution:

    def average(self, a, b):
      
        counting = b.count("out")
        if counting == 0:
            return -1
        sum_val = sum(a)
        return math.ceil(sum_val / counting)
