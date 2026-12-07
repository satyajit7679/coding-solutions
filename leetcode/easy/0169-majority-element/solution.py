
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
