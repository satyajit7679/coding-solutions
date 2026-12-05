class Solution:
    def isSorted(self, arr):
        # code here
        def check(arr,low,high):
            if high >= len(arr):
                return True
                
            if arr[low] > arr[high]:
                return False
                
            return check(arr,low + 1,high + 1)
            
        return check(arr,0,1)
        