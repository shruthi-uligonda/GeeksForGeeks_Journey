# K-th of Two Sorted Arrays

class Solution:
    def kthElement(self, a, b, k):
        # code here
        new_arr = a + b
        sorted_arr = sorted(new_arr)
        return sorted_arr[k - 1]
