class Solution:
    def nonRepeatingChar(self,s):
        # code here
        freq = {}
        res = ""
        for ch in s:
            if ch in freq:
                freq[ch] += 1
            else:
                freq[ch] = 1
                
        for i in freq:
            if freq[i] == 1:
                return i
                
        return "$"
    