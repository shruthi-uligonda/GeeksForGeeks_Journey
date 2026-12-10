# Maximize Sum After K Negotiations

class Solution:

    def maximizeSum(self, arr: list[int], k: int) -> int:
        """ code here """
        arr.sort()
        for i in range(len(arr)):
            if arr[i] < 0 and k > 0:
                arr[i] = abs(arr[i])
                k -= 1
                
        if k % 2 == 1:
            arr.sort()
            arr[0] = -arr[0]
        return sum(arr)
