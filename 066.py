# Sum of Array

class Solution:
	def arraySum(self, arr):
   		# code here
   		sum_val = 0
   		for i in range(0, len(arr)):
   		    sum_val += arr[i]
   		return sum_val
