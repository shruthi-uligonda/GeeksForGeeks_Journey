# Duck Number

class Solution:

    def checkDuck(self, s: str) -> bool:
        """ code here """
        if s[0] == '0':
            return False
        for i in range(1, len(s)):
            if s[i] == '0':
                return True
        return False
