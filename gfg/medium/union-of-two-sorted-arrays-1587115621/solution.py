class Solution:
    def findUnion(self, a, b):
        # code here 
        n = len(a)
        m = len(b)
        res = []
        i = 0
        j = 0
        
        while i < n and j < m:
            if a[i] < b[j]:
                if not res or a[i] != res[-1]:
                    res.append(a[i])
                i += 1
            else:
                if not res or b[j] != res[-1]:
                    res.append(b[j])
                j += 1
        
        while i < n:
            if not res or a[i] != res[-1]:
                res.append(a[i])
            i += 1
            
        while j < m:
            if not res or b[j] != res[-1]:
                res.append(b[j])
            j += 1
            
            
        return res
                