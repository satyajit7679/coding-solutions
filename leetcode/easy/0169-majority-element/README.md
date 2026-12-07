# Majority Element

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array `nums` of size `n`, return  *the majority element*.

The majority element is the element that appears more than `⌊n / 2⌋` times. You may assume that the majority element always exists in the array.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [3,2,3]
Output: 3

```

 **Example 2:** 

```
Input: nums = [2,2,1,1,1,2,2]
Output: 2

```

 

 **Constraints:** 

- n == nums.length
- 1 <= n <= 5 * 104
- -109 <= nums[i] <= 109
- The input is generated such that a majority element will exist in the array.

 

 **Follow-up:**  Could you solve the problem in linear time and in `O(1)` space?

## Solution

**Language:** Python  
**Runtime:** 28 ms (beats 13.69%)  
**Memory:** 21.5 MB (beats 38.25%)  
**Submitted:** 2026-12-07T11:07:47.433Z  

```py
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq = {}
        max_ele = 0
        
        for i in range(len(nums)):
            if nums[i] in freq:
                freq[nums[i]] += 1
            else:
                freq[nums[i]] = 1

        for i in freq:
            if freq[i] > max_ele:
                max_ele = freq[i]
                res = i

        return res
        
```

---

[View on LeetCode](https://leetcode.com/problems/majority-element/)