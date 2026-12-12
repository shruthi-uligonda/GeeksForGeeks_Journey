# First Letter of Every Word

class Solution:
	def firstAlphabet(self, s):
		# code here
		string = s[0]
		for i in range(len(s)):
		    if s[i] == " ":
		        string += s[i + 1]
		return string
