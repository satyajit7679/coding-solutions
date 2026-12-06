# House Robber

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed, the only constraint stopping you from robbing each of them is that adjacent houses have security systems connected and  **it will automatically contact the police if two adjacent houses were broken into on the same night**.

Given an integer array `nums` representing the amount of money of each house, return  *the maximum amount of money you can rob tonight  **without alerting the police***.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [1,2,3,1]
Output: 4
Explanation: Rob house 1 (money = 1) and then rob house 3 (money = 3).
Total amount you can rob = 1 + 3 = 4.

```

 **Example 2:** 

```
Input: nums = [2,7,9,3,1]
Output: 12
Explanation: Rob house 1 (money = 2), rob house 3 (money = 9) and rob house 5 (money = 1).
Total amount you can rob = 2 + 9 + 1 = 12.

```

 

 **Constraints:** 

- 1 <= nums.length <= 100
- 0 <= nums[i] <= 400

## Solution

**Language:** Python  
**Runtime:** 1 ms (beats 11.38%)  
**Memory:** 19.4 MB (beats 10.41%)  
**Submitted:** 2026-12-06T11:25:27.355Z  

```py
class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        dp = []
        for i in range(len(nums)):
            dp.append([-1, -1])

        def fun(a, n, i, free):
            if i == n:
                return 0

            if dp[i][free] != -1:
                return dp[i][free]

            if free == 0:
                dp[i][free] = fun(a, n, i + 1, 1)
                return dp[i][free]

            c1 = a[i] + fun(a, n, i + 1, 0)
            c2 = fun(a, n, i + 1, 1)
            dp[i][free] = max(c1, c2)
            return dp[i][free]

        return fun(nums, n, 0, 1)
        
```

---

[View on LeetCode](https://leetcode.com/problems/house-robber/)