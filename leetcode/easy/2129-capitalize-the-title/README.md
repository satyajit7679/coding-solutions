# Capitalize the Title

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given a string `title` consisting of one or more words separated by a single space, where each word consists of English letters.  **Capitalize**  the string by changing the capitalization of each word such that:

- If the length of the word is 1 or 2 letters, change all letters to lowercase.
- Otherwise, change the first letter to uppercase and the remaining letters to lowercase.

Return  *the  **capitalized*** `title`.

 

Original
Python3
 **Example 1:** 

```
Input: title = "capiTalIze tHe titLe"
Output: "Capitalize The Title"
Explanation:
Since all the words have a length of at least 3, the first letter of each word is uppercase, and the remaining letters are lowercase.

```

 **Example 2:** 

```
Input: title = "First leTTeR of EACH Word"
Output: "First Letter of Each Word"
Explanation:
The word "of" has length 2, so it is all lowercase.
The remaining words have a length of at least 3, so the first letter of each remaining word is uppercase, and the remaining letters are lowercase.

```

 **Example 3:** 

```
Input: title = "i lOve leetcode"
Output: "i Love Leetcode"
Explanation:
The word "i" has length 1, so it is lowercase.
The remaining words have a length of at least 3, so the first letter of each remaining word is uppercase, and the remaining letters are lowercase.

```

 

 **Constraints:** 

- 1 <= title.length <= 100
- title consists of words separated by a single space without any leading or trailing spaces.
- Each word consists of uppercase and lowercase English letters and is non-empty.

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.2 MB (beats 57.38%)  
**Submitted:** 2026-12-09T18:04:08.153Z  

```py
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
        
        
```

---

[View on LeetCode](https://leetcode.com/problems/capitalize-the-title/)