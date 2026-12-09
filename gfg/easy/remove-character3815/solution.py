class Solution:
    def removeChars(self, s1: str, s2: str) -> str:
        # code here
        ans = ""
        for ch in s1:
            if ch not in s2:
               ans += ch
               
        return ans