class Solution:
    def capitalizeTitle(self, title: str) -> str:
        n = len(title)
        words = title.split()
        ans = []
        

        for word in words:
            if len(word) <= 2:
                ans.append(word.lower())
            else:
                ans.append(word[0].upper() + word[1:].lower())
            
        return " ".join(ans)
        
        