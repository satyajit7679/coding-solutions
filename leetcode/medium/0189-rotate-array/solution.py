class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k % n
        for j in range(k):
            last = nums[n - 1]
            i = n - 1
            while i > 0:
                nums[i] = nums[i - 1]
                i -= 1

            nums[0] = last

        