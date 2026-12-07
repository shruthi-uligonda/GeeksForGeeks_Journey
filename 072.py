# Count Odd and Even

class Solution:
	def countOddEven(self, arr):
		#Code here
		count1 = count2 = 0
		for i in range(len(arr)):
		    if arr[i] % 2 == 0:
		        count1 += 1
		    else:
		        count2 += 1
        return count2, count1
