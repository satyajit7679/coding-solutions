# Intersection of Two Sorted Arrays

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two  **sorted**  arrays  **a[]**  and  **b[]**, where each array may contain duplicate elements, return the elements in the  **intersection**  of the two arrays in  **sorted**  order.

 **Note:**  Intersection of two arrays can be defined as the set containing distinct common elements that are present in both of the arrays.

 **Examples:** 

```
Input: a[] = [1, 1, 2, 2, 2, 4], b[] = [2, 2, 4, 4]
Output: [2, 4]
Explanation: Distinct common elements in both the arrays are: 2 and 4.
```

```
Input: a[] = [1, 2], b[] = [3, 4]
Output: []
Explanation: No common elements.
```

```
Input: a[] = [1, 2, 3], b[] = [1, 2, 3]
Output: [1, 2, 3]
Explanation: All elements are common.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-29T14:34:50.911Z  

```py
class Solution:
    def intersection(self,a, b):
        # code here
        n = len(a)
        m = len(b)
        res = []
        i = 0
        j = 0
        while i < n and j < m:
            if a[i] < b[j]:
                i += 1
            elif b[j] < a[i]:
                j += 1
            else:
                if not res or a[i] != res[-1]:
                    res.append(a[i])
                i += 1
            
        return res
            
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/intersection-of-two-sorted-arrays-with-duplicate-elements/1)