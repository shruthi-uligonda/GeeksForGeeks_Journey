# Array with All palindromes

class Solution:
    def isPalinArray(self, arr):
         # code here
        for num in arr:
            s = str(num)
            left = 0
            right = len(s) - 1
            while left < right:
                if s[left]!= s[right]:
                    return False
                left += 1
                right -= 1
        return True
