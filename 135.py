# Count a Digit in Array

class Solution:
    def countDigitK(self, k, arr):
        # code here
        count = 0
        for num in arr:
            while num > 0:
                rem = num % 10
                if rem == k:
                    count += 1
                num //= 10
        return count
