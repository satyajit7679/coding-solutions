class Solution:
    def checkString(self, s: str) -> int:
        # code here
        v = 0
        c = 0
        for ch in s:
            if ch == "a" or ch == "e" or ch == "i" or ch == "o" or ch == "u":
                v += 1
            else:
                c += 1
        
        if v > c:
            return 1
        elif v < c:
            return -1
        else:
            return 0