# Perfect Cubes in a Range

class Solution:
    def properCubes(self, a, b):
        # code here
        ans = []
        i = 1
        while i * i * i <= b:
            cube = i * i * i 
            if cube >= a:
                ans.append(cube)
            i += 1
        return ans if ans else [-1]
