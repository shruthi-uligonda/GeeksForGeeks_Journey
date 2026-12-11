# Maximum Area Rectangle

class Solution:
    def calArea(self, arr: list[list[int]]) -> int:
        # code here
        n = len(arr)
        max_area = [1] * n
        for i in range(len(arr)):
            max_area[i] = arr[i][0] * arr[i][1]
        return max(max_area)
