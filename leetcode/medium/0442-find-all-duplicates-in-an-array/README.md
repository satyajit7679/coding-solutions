# Find All Duplicates in an Array

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums` of length `n` where all the integers of `nums` are in the range `[1, n]` and each integer appears  **at most**   **twice**, return  *an array of all the integers that appears  **twice***.

You must write an algorithm that runs in `O(n)` time and uses only  *constant*  auxiliary space, excluding the space needed to store the output

 

Original
Python3
 **Example 1:** 

```
Input: nums = [4,3,2,7,8,2,3,1]
Output: [2,3]

```

 **Example 2:** 

```
Input: nums = [1,1,2]
Output: [1]

```

 **Example 3:** 

```
Input: nums = [1]
Output: []

```

 

 **Constraints:** 

- n == nums.length
- 1 <= n <= 105
- 1 <= nums[i] <= n
- Each element in nums appears once or twice.

## Solution

**Language:** Python  
**Runtime:** 38 ms (beats 37.86%)  
**Memory:** 35.3 MB (beats 21.80%)  
**Submitted:** 2026-12-02T11:48:28.214Z  

```py
class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        freq = {}
        res = []
        for ele in nums:
            if ele in freq:
                freq[ele] += 1
            else:
                freq[ele] = 1

        for i in freq:
            if freq[i] == 2:
                res.append(i)

        return res
        
```

---

[View on LeetCode](https://leetcode.com/problems/find-all-duplicates-in-an-array/)