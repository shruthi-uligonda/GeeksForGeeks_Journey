# Alternate Positive Negative

class Solution:
    def rearrange(self, arr):
        # code here
        pos = []
        neg = []
        result = []
        for i in range(len(arr)):
            if arr[i] >= 0:
                pos.append(arr[i])
            else:
                neg.append(arr[i])
        n = min(len(pos), len(neg))
        for i in range(n):
            result.append(pos[i])
            result.append(neg[i])
        for i in range(n, len(pos)):
            result.append(pos[i])
        for i in range(n, len(neg)):
            result.append(neg[i])
        arr[:] = result
        return result
