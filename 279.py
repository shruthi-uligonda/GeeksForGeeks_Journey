# Same Odd-Even Digit Sum

class Solution:

    def checkDigitSums(self, s):
        """ code here """
        even_sum = odd_sum = 0
        for i in range(len(s)):
            digit = int(s[i])
            if (i + 1) % 2 == 1:
                odd_sum += digit
            else:
                even_sum += digit 
        return odd_sum == even_sum
