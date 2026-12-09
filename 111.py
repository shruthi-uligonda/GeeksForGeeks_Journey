# Array Leaders

class Solution:
    def leaders(self, arr):
        # code here
        result = []
        curr_max = arr[-1]
        result.append(curr_max)
        for i in range(len(arr) - 2, -1, -1):
            if arr[i] >= curr_max:
                curr_max = arr[i]
                result.append(arr[i])
        result.reverse()
        return result
