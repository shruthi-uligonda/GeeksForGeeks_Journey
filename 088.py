# Reverse Subarray

class Solution:
	def reverseSubArray(self,arr,l,r):
		# code here
		arr[l - 1:r] = arr[l - 1:r][::-1] 
		# Reverse the array with slicing using l and r
		return arr 
