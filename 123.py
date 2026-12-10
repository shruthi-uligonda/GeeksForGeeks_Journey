# First and Last in Unsorted Array

class Solution:
    def findIndex (self, arr, key):
        #code here
        start_index = end_index = -1
        for i in range(len(arr)):
            if arr[i] == key:
                if start_index == -1:
                    start_index = i
                end_index = i
        return [start_index, end_index]
