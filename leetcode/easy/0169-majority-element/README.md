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
**Runtime:** 11 ms (beats 58.14%)  
**Memory:** 21.6 MB (beats 14.80%)  
**Submitted:** 2026-12-07T11:11:40.282Z  

```py

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        ele = 0
        count = 0

        for i in range(len(nums)):
            if count == 0:
                ele = nums[i]

            if ele == nums[i]:
                count += 1
            else:
                count -= 1

        return ele

```

---

[View on LeetCode](https://leetcode.com/problems/majority-element/)