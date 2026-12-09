# Duplicates In Limited Range Array

class Solution:
    def findDuplicates(self, arr):
        # code here
        seen = set()
        new_result = []
        for num in arr:
            if num not in seen:
                seen.add(num)
            else:
                new_result.append(num)
        return new_result
