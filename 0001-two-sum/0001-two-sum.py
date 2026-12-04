class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d={}
        for i in range(len(nums)):
            rsum= target - nums[i]
            if rsum in d:
                return [i,d[rsum]]
            d[nums[i]]=i
        