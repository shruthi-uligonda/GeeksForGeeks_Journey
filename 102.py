# Even Occurring Elements

class Solution:
    def findEvenOccurrences(self, arr):
        # code here
        freq = {}
        for i in range(len(arr)):
            if arr[i] in freq:
                freq[arr[i]] += 1
            else:
                freq[arr[i]] = 1
        result = []
        for num, count in freq.items():
            if count % 2 == 0:
                result.append(num)
        return result if result else [-1]
