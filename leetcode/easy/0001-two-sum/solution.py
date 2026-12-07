class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        freq = {}
        need = 0
        for i in range(len(nums)):
            need = target - nums[i]
            if need in freq:
                return [freq[need],i]
            else:
                freq[nums[i]] = i 
        