# Numbers with Given Digit

class Solution:
    def findNumbers(self, n, d):
        # code here
        target = str(d)
        result = []
        for num in range(n + 1):
            if target in str(num):
                result.append(num)
        return result
