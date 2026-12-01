# Best Time to Buy and Sell Stock

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given an array `prices` where `prices[i]` is the price of a given stock on the `ith` day.

You want to maximize your profit by choosing a  **single day**  to buy one stock and choosing a  **different day in the future**  to sell that stock.

Return  *the maximum profit you can achieve from this transaction*. If you cannot achieve any profit, return `0`.

 

Original
Python3
 **Example 1:** 

```
Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.

```

 **Example 2:** 

```
Input: prices = [7,6,4,3,1]
Output: 0
Explanation: In this case, no transactions are done and the max profit = 0.

```

 

 **Constraints:** 

- 1 <= prices.length <= 105
- 0 <= prices[i] <= 104

## Solution

**Language:** Python  
**Runtime:** 77 ms (beats 10.20%)  
**Memory:** 28.8 MB (beats 20.66%)  
**Submitted:** 2026-12-01T11:32:34.620Z  

```py
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        res = 0
        b = float('inf')
        p = 0
        for i in range(len(prices)):
            b = min(prices[i],b)
            if b <= prices[i]:
                p = prices[i] - b
                res = max(res,p)

        return res 
        
```

---

[View on LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)