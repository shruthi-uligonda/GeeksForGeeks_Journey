# Split Array Elements into Bounded Parts

class Solution:
    def totalCount(self, k, arr):
        # code here
        count = 0
        for i in range(len(arr)):
            if arr[i] == 0:
                count += 1
                continue
            if arr[i] > k:
                count += arr[i] // k
                arr[i] %= k
            if 0 < arr[i] <= k:
                count +=1
        return count
