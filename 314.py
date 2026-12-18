# Rearrange Array Alternately

class Solution:
    def rearrange(self, arr):
        # code here
        arr.sort()
        mid = len(arr) // 2
        first_arr = arr[:mid]
        second_arr = sorted(arr[mid:], reverse = True)
        left1 = 0
        left2 = 0
        new_arr = []
        
        while left1 < len(second_arr) or left2 < len(first_arr):
            if left1 < len(second_arr):
                new_arr.append(second_arr[left1])
                left1 += 1
            if left2 < len(first_arr):
                new_arr.append(first_arr[left2])
                left2 += 1
        arr[:] = new_arr
