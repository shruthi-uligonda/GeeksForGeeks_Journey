# Array Product Even or Odd

class Solution:
    def isProductEven(self, arr: list[int]) -> bool:
        # code here 
        for ch in arr:
            if ch % 2 == 0:
                return True
        else:
            return False
