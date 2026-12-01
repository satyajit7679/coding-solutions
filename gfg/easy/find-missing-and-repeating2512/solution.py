class Solution:
    def findTwoElement(self, arr):
        # code here
        freq = {}
        n = len(arr)
        for i in range(len(arr)):
            if arr[i] in freq:
                freq[arr[i]] = freq[arr[i]] + 1
            else:
                freq[arr[i]] = 1
        m = 0
        r = 0
        for i in range(1,n + 1):
            if i not in freq:
                m = i
            elif freq[i] > 1:
                r = i
                
            
        return [r,m]