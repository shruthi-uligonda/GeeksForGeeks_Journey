# Elements Less Than K

class Solution:
    def elementsLessThanK(self, arr: list[int], k: int) -> list[int]:
        # code here 
        result = []
        for i in range(len(arr)):
            if arr[i] < k:
                result.append(arr[i])
        return result
