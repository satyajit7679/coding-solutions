class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        freq = {}
        res = []
        for ele in nums:
            if ele in freq:
                freq[ele] += 1
            else:
                freq[ele] = 1

        for i in freq:
            if freq[i] == 2:
                res.append(i)

        return res
        