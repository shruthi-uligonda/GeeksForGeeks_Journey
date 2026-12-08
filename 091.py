# Absolute Digit Diff in 1 Array

class Solution:
    def getDigitDiff1AndLessK(self, arr: list[int], k: int) -> list[int]:
        # code here
        result = []
        for num in arr:
            if num >= k or num < 10:
                continue
            s = str(num)
            is_valid = True
            for j in range(len(s) - 1):
                if abs(int(s[j]) - int(s[j + 1])) != 1:
                    is_valid = False
                    break
            if is_valid:
                result.append(num)
        return result
                    
