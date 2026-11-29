class Solution:
    def leaders(self, arr):
        # code here
        n = len(arr)
        res = []
        res.append(arr[n - 1])
        id = n - 1
        i = n - 2
        while i >= 0:
            if arr[i] >= arr[id]:
                res.append(arr[i])
                id = i
            i -= 1    
        res.reverse()
        return res