# Palindrome Digit Sum

class Solution:
    def isDigitSumPalindrome(self, n):
        #code here
        temp = n
        rem = 0
        while temp > 0:
            rem += temp % 10
            temp //= 10
        string = str(rem)
        return string == string[::-1]
            
