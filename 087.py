# Segregate Even and Odd numbers

class Solution:

	def segregateEvenOdd(self,arr):
		# code here
		even = []
		odd = []
		for num in arr:
		    if num % 2 == 0:
		        even.append(num)
		    else:
		        odd.append(num)
		even.sort()
		odd.sort()
		arr[:] = even + odd
		return arr
