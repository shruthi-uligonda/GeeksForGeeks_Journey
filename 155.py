# Check for Binary String

class Solution:
    def isBinary(self, s):
        # code here
        for ch in s:
            if ch != "0" and ch != "1":
                return False
        return True
        
        # return all(ch in ('0', '1') for ch in s)
