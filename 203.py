# Shortest Direction

class Solution:
    def shortestPath(self, s):
        # code here
        x = y = 0
        for move in s:
            if move == 'N':
                y += 1
            elif move == 'S':
                y -= 1
            elif move == 'E':
                x += 1
            elif move == 'W':
                x -= 1
        result = []
        if x > 0:
            result.append('E' * x)
        if y > 0:
            result.append('N' * y)
        if y < 0:
            result.append('S' * (-y))
        if x < 0:
            result.append('W' * (-x))
        return "".join(result)
