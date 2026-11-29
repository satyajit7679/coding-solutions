class Solution:
    def intersection(self,a, b):
        # code here
        n = len(a)
        m = len(b)
        res = []
        i = 0
        j = 0
        while i < n and j < m:
            if a[i] < b[j]:
                i += 1
            elif b[j] < a[i]:
                j += 1
            else:
                if not res or a[i] != res[-1]:
                    res.append(a[i])
                i += 1
            
        return res
            