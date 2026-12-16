# Adam Number

class Solution:
    def checkAdamOrNot(self, n):
        """ code here """
        temp1 = n
        value1 = n ** 2
        rev1 = rev2 = 0
        
        while temp1 > 0:
            digit = temp1 % 10
            rev1 = (rev1 * 10) + digit
            temp1 //= 10
            
        value2 = rev1 ** 2
        temp2 = value1
        
        while temp2 > 0:
            digit = temp2 % 10
            rev2 = (rev2 * 10) + digit
            temp2 //= 10
            
        if rev2 == value2:
            return True
        else:
            return False
