# Floating Point Number Even or Odd

class Solution:
    def isEven(self, s):
        #  code here
        if '.' in s:
            integer_part, fractional_part = s.split('.', 1)
            fractional_part = fractional_part.rstrip('0')
            if fractional_part:
                return int(fractional_part[-1]) % 2 == 0
            return int(integer_part[-1]) % 2 == 0
        return int(s[-1]) % 2 == 0
