class Solution:
    def firstNonRepeating(self, arr): 
        # code here
        freq = {}
        for ele in arr:
            if ele in freq:
                freq[ele] += 1
            else:
                freq[ele] = 1
                
        for i in freq:
            if freq[i] == 1:
                return i
                
        return 0
                
    
