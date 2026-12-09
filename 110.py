# Occurrences of Consecutive 3 Numbers

class Solution:
    def specialIntegers(self, arr: list[int]) -> int:
        # code here
        unique_arr = set(arr)
        count = 0
        for x in unique_arr:
            if (x - 1) in unique_arr and (x + 1) in unique_arr:
                count += 1
        return count
