# Even Odd Positions

class Solution:
    def totalFine(self, date, car, fine):
        #Code here
        fine_sum = 0
        for i in range(len(car)):
            if date % 2 == 0 and car[i] % 2 != 0:
                fine_sum += fine[i]
            elif date % 2 != 0 and car[i] % 2 == 0:
                fine_sum += fine[i]
        return fine_sum
    
