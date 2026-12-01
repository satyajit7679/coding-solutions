# Missing And Repeating

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an unsorted array  **arr[]** of size  **n**, containing elements from the range  **1** to **n**, it is known that one number in this range is missing, and another number occurs twice in the array, find the both numbers.

**Examples:
**

```
Input: arr[] = [2, 2]
Output: [2, 1]
Explanation: Repeating number is 2 and the missing number is 1.
```

```
Input: arr[] = [1, 3, 3] 
Output: [3, 2]
Explanation: Repeating number is 3 and the missing number is 2.
```

```
Input: arr[] = [4, 3, 6, 2, 1, 1]
Output: [1, 5]
Explanation: Repeating number is 1 and the missing number is 5.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-01T14:52:00.920Z  

```py
class Solution:
    def findTwoElement(self, arr):
        # code here
        freq = {}
        n = len(arr)
        for i in range(len(arr)):
            if arr[i] in freq:
                freq[arr[i]] = freq[arr[i]] + 1
            else:
                freq[arr[i]] = 1
        m = 0
        r = 0
        for i in range(1,n + 1):
            if i not in freq:
                m = i
            elif freq[i] > 1:
                r = i
                
            
        return [r,m]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/find-missing-and-repeating2512/1)