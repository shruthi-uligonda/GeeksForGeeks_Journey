# Limited Digit Count Numbers with 0 as Digit

class Solution:
    def findCountUpto(self, d):
        # code here  
        if d <= 1:
            return 0
        total_up_to_d = (10 ** d) - 1
        no_zero_up_to_d = (9 * ((9 ** d) - 1)) // 8
        return total_up_to_d - no_zero_up_to_d
        
