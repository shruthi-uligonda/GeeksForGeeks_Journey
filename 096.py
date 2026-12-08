# Min Sum Conditional Pair From Two Arrays

class Solution:
    def minSum(self, a: list[int], b: list[int]) -> int:
        # code here
        idx1 = 0
        min_a1 = a[0]
        for i in range(len(a)):
            if a[i] < min_a1:
                min_a1 = a[i]
                idx1 = i
        min_b1 = float('inf')
        for j in range(len(b)):
            idx2 = j
            if b[j] < min_b1 and j != idx1:
                min_b1 = b[j]
        idx2 = 0
        min_b2 = b[0]
        for j in range(len(b)):
            if b[j] < min_b2:
                min_b2 = b[j]
                idx2 = j
        min_a2 = float('inf')
        for i in range(len(a)):
            if a[i] < min_a2 and i != idx2:
                min_a2 = a[i]
                
        return min(min_a1 + min_b1, min_a2 + min_b2)
