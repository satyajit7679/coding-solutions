class Solution:
    def removeDuplicate(self, arr):
        # code here
        freq = {}
        res = []
        for ele in arr:
            freq[ele] = freq.get(ele,0) + 1
            
        for key,count in freq.items():
            res.append(key)
            
        return res
