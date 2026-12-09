# Count Prefix Maximums

class Solution:
    def countElements(self, arr):
        # code here
        count = 1
        current_max = arr[0]
        for i in range(1, len(arr)):
            if arr[i] > current_max:
                current_max = arr[i]
                count += 1
        return count
