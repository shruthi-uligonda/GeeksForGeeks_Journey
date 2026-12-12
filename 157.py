# Binary Substrings with Corners as 1

class Solution:
    def binarySubstring(self, s):
        #code here
        ones = s.count('1')
        return (ones * (ones - 1) // 2)
