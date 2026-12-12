# Reverse Vowels

class Solution:
    def modify(self, s):
        # code here
        chars = list(s)
        vowels = "aeiouAEIOU"
        left = 0
        right = len(s) - 1
        while left < right:
            if chars[left] not in vowels:
                left += 1
            elif chars[right] not in vowels:
                right -= 1
            else:
                chars[left], chars[right] = chars[right], chars[left]
                left += 1
                right -= 1
        return "".join(chars)
