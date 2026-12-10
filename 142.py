# Swap All with Next of Next

class Solution:
    def swapElements(self, arr: list[int]) -> None:
        # code here
        if len(arr) <= 2:
            return arr
        for i in range(len(arr) - 2):
            arr[i], arr[i + 2] = arr[i + 2], arr[i]
        return arr
