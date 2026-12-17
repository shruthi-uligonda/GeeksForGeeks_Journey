# Previous Smaller Element

class Solution:
	def prevSmaller(self, arr):
		# code here
		  stack = []
		  smallest = {}
		  
		  for i in range(len(arr) - 1, -1, -1):
		      while stack and arr[i] < arr[stack[-1]]:
		          val = stack.pop()
		          smallest[val] = arr[i]
		      stack.append(i)
		      
		  result = []
		  for i in range(len(arr)):
		      result.append(smallest.get(i, -1))
		  return result
