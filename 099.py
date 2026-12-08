# Average Count Array

class Solution:
    def countArray(self, arr, x):
        # code here
        freq = {}
        for num in arr:
            freq[num] = freq.get(num, 0) + 1
        result = []
        for i in range(len(arr)):
            avg = ((arr[i] + x)// 2)
            count = freq.get(avg, 0)
            result.append(count)
        return result
