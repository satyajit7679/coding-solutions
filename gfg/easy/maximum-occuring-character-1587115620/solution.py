class Solution:
    def maxOccurringChar(self, s: str) -> str:
        # code here
        freq = {}
        c = 0
        ans = ""
        for ch in s:
            if ch in freq:
                freq[ch] += 1
            else:
                freq[ch] = 1
                
        for i in freq:
            if freq[i] > c:
                ans = i
                c = freq[i]
            elif freq[i] == c and i < ans:
                ans = i
                
        return ans