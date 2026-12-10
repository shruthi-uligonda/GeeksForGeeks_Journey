# Maximum Gap

class Solution:
	def maxDiff(self, arr):
	    # code here
	    arr.sort()
	    max_gap = 0
	    for i in range(len(arr) - 1):
	        value = (arr[i + 1] - arr[i])
	        if value > max_gap:
	            max_gap = value
	    return max_gap
	        
