# Maximum Product of Three Numbers

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given an integer array `nums`.

Find three numbers whose product is  **maximum**  and return the  **maximum**  product.

 

Original
Python3
 **Example 1:** 

 **Input:**  nums = [1,2,-3]

 **Output:**  -6

 **Explanation:** 

The only three numbers are 1, 2, and -3, so the maximum product is `1  *2*  -3 = -6`.

 **Example 2:** 

 **Input:**  nums = [1,2,3,4]

 **Output:**  24

 **Explanation:** 

The largest product comes from the three greatest numbers: `2  *3*  4 = 24`.

 **Example 3:** 

 **Input:**  nums = [-1,-2,-3]

 **Output:**  -6

 **Explanation:** 

The only three numbers are -1, -2, and -3, so the maximum product is `(-1)  *(-2)*  (-3) = -6`.

 

 **Constraints:** 

- 3 <= nums.length <= 104
- -1000 <= nums[i] <= 1000

## Solution

**Language:** Python  
**Runtime:** 21 ms (beats 50.82%)  
**Memory:** 20.3 MB (beats 36.24%)  
**Submitted:** 2026-12-01T12:18:41.766Z  

```py
class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort()

        n = len(nums)

        return max(
            nums[n-1] * nums[n-2] * nums[n-3],
            nums[0] * nums[1] * nums[n-1]
        )
```

---

[View on LeetCode](https://leetcode.com/problems/maximum-product-of-three-numbers/)