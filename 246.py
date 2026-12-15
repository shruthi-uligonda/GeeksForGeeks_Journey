# Distance Between 2 Points

import math
class Solution:
    def distance(self, x1: int, y1: int, x2: int, y2: int) -> int:
        # code here
        value = (x2 - x1)** 2 + (y2 - y1) ** 2
        new_value = math.sqrt(value)
        return round(new_value)
