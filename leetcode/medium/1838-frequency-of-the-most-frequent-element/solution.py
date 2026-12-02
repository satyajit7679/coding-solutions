class Solution:
    def maxFrequency(self, nums: list[int], k: int) -> int:
        nums.sort()
        res = 0
        left = 0
        total = 0
        for right in range(len(nums)):
            total += nums[right]
            while True:
                w = right - left + 1
                need = nums[right] * w
                have = need - total

                if have <= k:
                    break
                
                total -= nums[left]
                left += 1

            res = max(res,right - left + 1)

        return res
