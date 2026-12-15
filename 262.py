# Perfect Squares in a Range

class Solution:
    def numOfPerfectSquares(self, a, b):
        # code here
        count = 0
        for i in range(a, b + 1):
            if (i ** 0.5) % 1 == 0:
        # Underoot(i) -> x ** 1/2 -> x ** 0.5 
                count += 1 
        # If the number % 1 gives 0.0 is a perfect sqaure
        return count
