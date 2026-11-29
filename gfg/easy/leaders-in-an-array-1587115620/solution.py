class Solution:
    def leaders(self, arr):
        # code here
        n = len(arr)
        res = []
        res.append(arr[n - 1])
        id = n - 1
        for i in range(n - 2,-1,-1):
            if arr[i] >= arr[id]:
                res.append(arr[i])
                id = i
                
        res.reverse()
        return res