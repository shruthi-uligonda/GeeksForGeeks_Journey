# Find Kth Digit

class Solution:
    def kthDigit(self, a, b, k):
        # code here
        value = a ** b
        temp = value
        while k > 0:
            rem = temp % 10
            temp //= 10
            k -= 1
        return rem
