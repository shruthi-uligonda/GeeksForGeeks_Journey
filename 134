# K-th Missing in Sorted

class Solution:
    def KthMissingElement(self, arr, k): 
        # Code Here
        dp = [-1] * (arr[-1] + 1)
        for i in range(len(arr)):
            if dp[arr[i]] == -1:
                dp[arr[i]] = arr[i]
        for j in range(arr[0], len(dp)):
            if dp[j] == -1:
                k -= 1
                if k == 0:
                    return j
        return -1
