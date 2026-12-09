# Buildings with Sunlight

class Solution:
    def visibleBuildings(self, arr):
        # code here
        count = 1
        new_building = arr[0]
        for i in range(1, len(arr)):
            if arr[i] < new_building:
                continue
            else:
                count += 1
                new_building = arr[i]
        return count
