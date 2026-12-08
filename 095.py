# winner in Pairwise

class Solution:
    def countryAtWar(self, arr1, arr2):
        # code here
        count_a = count_b = 0
        for i in range(len(arr1)):
            if arr1[i] > arr2[i]:
                count_a += 1
            elif arr1[i] < arr2[i]:
                count_b += 1
            else:
                count_a += 1
                count_b += 1
        if count_a > count_b:
            return "A"
        elif count_a < count_b:
            return "B"
        else:
            return "DRAW"
