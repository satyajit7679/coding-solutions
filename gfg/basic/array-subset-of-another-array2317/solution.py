class Solution:
    def isArrayPresent(self, a, b):
        # code here
        freq = {}
        for ele in a:
            if ele in freq:
                freq[ele] += 1
            else:
                freq[ele] = 1
                
        for ele in b:
            if ele not in freq or freq[ele] == 0:
                return False
            else:
                freq[ele] -= 1
                
        return True
    
    
    
