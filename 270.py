# Disarium Number

class Solution:
    def isDisarium(self, n: int) -> bool:
        # code here
        disarium = count = 0
        temp1 = n
        while temp1 > 0:
            rem1 = temp1 % 10
            temp1 //= 10
            count += 1
        temp2 = n
        while temp2 > 0:
            rem2 = temp2 % 10
            disarium += (rem2 ** count)
            count -= 1
            temp2 //= 10
        return disarium == n
