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
        