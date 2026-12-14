# Sum of Natural Number Cubes

class Solution:
    def sumOfSeries(self, n: int) -> int:
        #code here
        cubes = 0
        for i in range(1, n + 1):
            cubes += i ** 3
        return cubes
