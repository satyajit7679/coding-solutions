# Frequency of Elements

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array  **`arr[]`**  of positive integers which may contain duplicate elements, return the  **frequency**  of each distinct element.

 **Examples:** 

```
Input: arr[] = [1, 2, 2, 3, 3, 5]
Output: [[1, 1], [2, 2], [3, 2], [5, 1]]
Explaiantion: Here element 1 and 5 occur 1 times, 2 and 3 occur 2 times.

```

```
Input: arr[] = [1, 5, 6, 7, 7]
Output: [[1, 1], [5, 1], [6, 1], [7, 2]]
Explanation: Here element 1, 5 and 6 occur 1 times, 7 occur 2 times.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-02T11:05:49.415Z  

```py
class Solution:
    def countFreq(self, arr):
        #code here
        res = []
        freq = {}
        for i in range(len(arr)):
            if arr[i] in freq:
                freq[arr[i]] += 1
            else:
                freq[arr[i]] = 1
                
        for key,count in freq.items():
            res.append([key,count])
            
        return res
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/frequency-of-elements--111353/1)