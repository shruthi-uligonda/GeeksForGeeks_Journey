# Adjacent 3 and Triangle

class Solution:
    def canMakeTriangle(self, arr):
        # code here
        res = []
        for i in range(len(arr) - 2):
            a, b, c = arr[i], arr[i + 1], arr[i + 2]
            if a + b > c and a+ c> b and b + c > a:
                res.append(1)
            else:
                res.append(0)
        return res
