# Next Smaller Element

class Solution:
	def nextSmallerEle(self, arr):
		# code here
		stack = []
		smallest = {}
		for i in range(len(arr)):
		    while stack and arr[i] < arr[stack[-1]]:
		        idx = stack.pop()
		        smallest[idx] = arr[i]
		    stack.append(i)
		while stack:
		    idx = stack.pop()
		    smallest[idx] = -1
		    
		res = []
		for i in range(len(arr)):
		    res.append(smallest[i])
		return res
