# Surface Area and Volume of Cuboid

class Solution:
    def find(self, l, b, h):
        # code here
        surface_area = 2 * (b * h + h * l + l * b)
        volume = (l * b * h)
        return [surface_area, volume]
