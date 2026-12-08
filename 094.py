# Half Ascending and Half Descending

class Solution:
    def customSort(self, arr):
        # code here
        mid = len(arr) // 2
        arr[:mid] = sorted(arr[:mid])
        arr[mid:] = sorted(arr[mid:], reverse = True)
        return arr
