class Solution:
    def countFreq(self, arr):
        #code here
        res = []
        freq = {}
        for i in range(len(arr)):
            if arr[i] in freq:
                freq[arr[i]] += 1
            else:
                freq[arr[i]] = 1
                
        for key,count in freq.items():
            res.append([key,count])
            
        return res