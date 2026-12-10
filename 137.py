# Even at Even Index and Odd at Odd

from typing import List


class Solution:

    def reArrange(self, arr: List[int]) -> List[int]:
        """ code here """
        n = len(arr)
        j = 1
        for i in range(0, n, 2):
            if arr[i] % 2 != 0:
                while j < n and arr[j] % 2 != 0:
                    j += 2
                arr[i], arr[j] = arr[j], arr[i]
        return arr
