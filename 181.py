# Remove Characters from Alphanumeric String

class Solution:
	def removeCharacters(self, s):
		# code here
		result = []
		for ch in s:
		    if ch.isalpha():
		        continue
		    else:
		        result.append(ch)
		return "".join(result)
