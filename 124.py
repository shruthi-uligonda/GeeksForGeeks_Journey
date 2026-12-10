# Swap Adjacent in Array

class Solution:
    def swapElements(self, arr: list[int]) -> None:
        # code here
        for i in range(len(arr) - 2):
            arr[i], arr[i + 2] = arr[i + 2], arr[i]
        return arr
